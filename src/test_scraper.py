#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from weather_scraper import WeatherScraper
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def main():
    cities = [
        {'name': '成都', 'pinyin': 'chengdu'},
    ]
    
    scraper = WeatherScraper()
    
    logger.info("开始测试爬取（仅爬取成都市 2025年1-2月）")
    
    df = scraper.scrape_cities(cities, year_start=2025, year_end=2025)
    
    if not df.empty:
        logger.info(f"\n成功获取 {len(df)} 条天气记录")
        
        csv_file, xlsx_file, summary_file = scraper.save_to_files(df, output_dir='output/test')
        
        logger.info("测试完成！")
        logger.info(f"CSV文件: {csv_file}")
        logger.info(f"XLSX文件: {xlsx_file}")
        
        print("\n数据预览：")
        print(df.head(10))
    else:
        logger.error("未能获取任何数据")

if __name__ == '__main__':
    main()
