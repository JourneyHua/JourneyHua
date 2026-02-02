#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
from tqdm import tqdm
import json

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/weather_scraper.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


class WeatherScraper:
    def __init__(self, base_url: str = "https://www.tianqihoubao.com"):
        self.base_url = base_url
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Connection': 'keep-alive',
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.progress_file = Path('data/progress.json')
        self.progress_data = self._load_progress()
        
    def _load_progress(self) -> Dict:
        if self.progress_file.exists():
            with open(self.progress_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}
    
    def _save_progress(self):
        self.progress_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.progress_file, 'w', encoding='utf-8') as f:
            json.dump(self.progress_data, f, ensure_ascii=False, indent=2)
    
    def _get_page(self, url: str, retries: int = 3) -> Optional[str]:
        for attempt in range(retries):
            try:
                time.sleep(1 + attempt * 0.5)
                response = self.session.get(url, timeout=10)
                response.encoding = 'gb2312'
                
                if response.status_code == 200:
                    return response.text
                else:
                    logger.warning(f"获取页面失败 (状态码: {response.status_code}): {url}")
                    
            except Exception as e:
                logger.error(f"请求异常 (尝试 {attempt + 1}/{retries}): {url} - {str(e)}")
                if attempt < retries - 1:
                    time.sleep(2 ** attempt)
                    
        return None
    
    def _extract_temperature(self, temp_str: str) -> tuple:
        try:
            temp_pattern = r'(\-?\d+)℃\s*/\s*(\-?\d+)℃'
            match = re.search(temp_pattern, temp_str)
            if match:
                high_temp = int(match.group(1))
                low_temp = int(match.group(2))
                return high_temp, low_temp
        except Exception as e:
            logger.error(f"温度提取失败: {temp_str} - {str(e)}")
        return None, None
    
    def _parse_monthly_page(self, html: str, city_name: str) -> List[Dict]:
        weather_data = []
        try:
            soup = BeautifulSoup(html, 'lxml')
            table = soup.find('table', {'class': 'weather-table'})
            
            if not table:
                logger.warning(f"未找到天气表格")
                return weather_data
            
            tbody = table.find('tbody')
            if not tbody:
                return weather_data
                
            rows = tbody.find_all('tr')
            
            for row in rows:
                try:
                    cols = row.find_all('td')
                    if len(cols) >= 3:
                        date_link = cols[0].find('a')
                        if date_link:
                            date_str = date_link.get_text(strip=True)
                            date_match = re.search(r'(\d{4})年(\d{2})月(\d{2})日', date_str)
                            if date_match:
                                date = f"{date_match.group(1)}-{date_match.group(2)}-{date_match.group(3)}"
                            else:
                                date = date_str
                        else:
                            continue
                        
                        weather_condition = cols[1].get_text(strip=True)
                        
                        temp_col = cols[2]
                        high_temp_tag = temp_col.find('span', {'class': 'temp-high'})
                        low_temp_tag = temp_col.find('span', {'class': 'temp-low'})
                        
                        if high_temp_tag and low_temp_tag:
                            high_temp_str = high_temp_tag.get_text(strip=True)
                            low_temp_str = low_temp_tag.get_text(strip=True)
                            high_temp = int(re.search(r'-?\d+', high_temp_str).group())
                            low_temp = int(re.search(r'-?\d+', low_temp_str).group())
                        else:
                            temp_text = temp_col.get_text(strip=True)
                            high_temp, low_temp = self._extract_temperature(temp_text)
                        
                        if high_temp is not None and low_temp is not None:
                            wind_info = cols[3].get_text(strip=True) if len(cols) > 3 else ''
                            
                            weather_data.append({
                                '城市': city_name,
                                '日期': date,
                                '天气状况': weather_condition,
                                '最高温度(°C)': high_temp,
                                '最低温度(°C)': low_temp,
                                '风力风向': wind_info
                            })
                            
                except Exception as e:
                    logger.error(f"解析行数据失败: {str(e)}")
                    continue
                    
        except Exception as e:
            logger.error(f"解析页面失败: {str(e)}")
            
        return weather_data
    
    def _get_available_months(self, city_pinyin: str) -> List[str]:
        url = f"{self.base_url}/lishi/{city_pinyin}.html"
        html = self._get_page(url)
        
        if not html:
            logger.error(f"无法获取城市页面: {city_pinyin}")
            return []
        
        soup = BeautifulSoup(html, 'lxml')
        month_links = []
        
        for link in soup.find_all('a', href=True):
            href = link['href']
            if '/lishi/' in href and '/month/' in href and '.html' in href:
                month_links.append(href)
        
        month_links = list(set(month_links))
        month_links.sort()
        
        return month_links
    
    def scrape_city(self, city_name: str, city_pinyin: str, year_start: int = 2024, year_end: int = 2025) -> List[Dict]:
        logger.info(f"开始爬取城市: {city_name} ({city_pinyin})")
        
        city_key = f"{city_pinyin}"
        if city_key in self.progress_data and self.progress_data[city_key].get('completed'):
            logger.info(f"{city_name} 已完成，跳过")
            return []
        
        all_weather_data = []
        
        month_links = self._get_available_months(city_pinyin)
        
        if not month_links:
            logger.warning(f"未找到 {city_name} 的月份链接，尝试默认年月范围")
            month_links = []
            for year in range(year_start, year_end + 1):
                for month in range(1, 13):
                    month_links.append(f'/lishi/{city_pinyin}/month/{year}{month:02d}.html')
        
        filtered_links = [link for link in month_links if any(str(year) in link for year in range(year_start, year_end + 1))]
        
        if not filtered_links:
            filtered_links = month_links[-24:] if len(month_links) > 24 else month_links
        
        logger.info(f"{city_name} 找到 {len(filtered_links)} 个月份页面")
        
        for month_link in tqdm(filtered_links, desc=f"爬取 {city_name}"):
            if not month_link.startswith('http'):
                url = f"{self.base_url}{month_link}"
            else:
                url = month_link
                
            html = self._get_page(url)
            
            if html:
                monthly_data = self._parse_monthly_page(html, city_name)
                all_weather_data.extend(monthly_data)
                logger.info(f"从 {url} 提取了 {len(monthly_data)} 条记录")
            else:
                logger.warning(f"无法获取页面: {url}")
            
            time.sleep(1)
        
        self.progress_data[city_key] = {
            'completed': True,
            'records': len(all_weather_data),
            'timestamp': datetime.now().isoformat()
        }
        self._save_progress()
        
        logger.info(f"{city_name} 爬取完成，共 {len(all_weather_data)} 条记录")
        
        return all_weather_data
    
    def scrape_cities(self, cities: List[Dict], year_start: int = 2024, year_end: int = 2025) -> pd.DataFrame:
        all_data = []
        
        for city_info in cities:
            city_name = city_info['name']
            city_pinyin = city_info['pinyin']
            
            try:
                city_data = self.scrape_city(city_name, city_pinyin, year_start, year_end)
                all_data.extend(city_data)
            except Exception as e:
                logger.error(f"爬取 {city_name} 时发生错误: {str(e)}")
                continue
        
        if all_data:
            df = pd.DataFrame(all_data)
            df = df.drop_duplicates(subset=['城市', '日期'], keep='first')
            df = df.sort_values(['城市', '日期'])
            return df
        else:
            logger.warning("未获取到任何数据")
            return pd.DataFrame()
    
    def save_to_files(self, df: pd.DataFrame, output_dir: str = 'output'):
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        csv_file = output_path / f'weather_data_{timestamp}.csv'
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        logger.info(f"CSV文件已保存: {csv_file}")
        
        xlsx_file = output_path / f'weather_data_{timestamp}.xlsx'
        with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='天气数据', index=False)
            
            worksheet = writer.sheets['天气数据']
            for idx, col in enumerate(df.columns):
                max_length = max(
                    df[col].astype(str).apply(lambda x: len(str(x).encode('utf-8'))).max(),
                    len(str(col).encode('utf-8'))
                )
                adjusted_width = min(max_length + 2, 50)
                worksheet.column_dimensions[chr(65 + idx)].width = adjusted_width / 2.5
        
        logger.info(f"XLSX文件已保存: {xlsx_file}")
        
        summary_file = output_path / f'summary_{timestamp}.txt'
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("天气数据汇总\n")
            f.write("=" * 60 + "\n\n")
            f.write(f"总记录数: {len(df)}\n")
            f.write(f"城市数量: {df['城市'].nunique()}\n")
            f.write(f"日期范围: {df['日期'].min()} 至 {df['日期'].max()}\n\n")
            
            f.write("各城市记录数:\n")
            f.write("-" * 60 + "\n")
            city_counts = df['城市'].value_counts()
            for city, count in city_counts.items():
                f.write(f"{city}: {count} 条记录\n")
            
            f.write("\n")
            f.write("=" * 60 + "\n")
            f.write("数据统计\n")
            f.write("=" * 60 + "\n\n")
            f.write(df.describe().to_string())
        
        logger.info(f"汇总文件已保存: {summary_file}")
        
        return csv_file, xlsx_file, summary_file


def main():
    cities = [
        {'name': '成都', 'pinyin': 'chengdu'},
        {'name': '重庆', 'pinyin': 'chongqing'},
        {'name': '林芝', 'pinyin': 'linzhi'},
        {'name': '西昌', 'pinyin': 'xichang'},
        {'name': '拉萨', 'pinyin': 'lasa'},
        {'name': '绵竹', 'pinyin': 'mianzhu'},
    ]
    
    scraper = WeatherScraper()
    
    logger.info("=" * 60)
    logger.info("开始爬取天气数据")
    logger.info("=" * 60)
    
    df = scraper.scrape_cities(cities, year_start=2024, year_end=2025)
    
    if not df.empty:
        logger.info(f"\n成功获取 {len(df)} 条天气记录")
        logger.info(f"涵盖 {df['城市'].nunique()} 个城市")
        
        csv_file, xlsx_file, summary_file = scraper.save_to_files(df)
        
        logger.info("=" * 60)
        logger.info("数据爬取完成！")
        logger.info("=" * 60)
        logger.info(f"CSV文件: {csv_file}")
        logger.info(f"XLSX文件: {xlsx_file}")
        logger.info(f"汇总文件: {summary_file}")
    else:
        logger.error("未能获取任何数据")


if __name__ == '__main__':
    main()
