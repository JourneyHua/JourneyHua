# 天气数据爬虫项目

## 项目简介

本项目是一个专门用于从天气后报网站(https://www.tianqihoubao.com)爬取历史天气数据的Python爬虫工具。能够自动爬取多个城市的历史天气记录，并生成CSV和XLSX格式的数据文件。

## 功能特性

- ✅ 支持多城市批量爬取
- ✅ 自动提取日期、温度、天气状况等信息
- ✅ 生成CSV和XLSX两种格式的输出文件
- ✅ 完善的错误处理和日志记录
- ✅ 支持断点续传功能
- ✅ 自动数据去重和验证
- ✅ 进度显示和统计报告
- ✅ 遵守爬虫协议，添加合理请求延迟

## 支持的城市

- 成都 (chengdu)
- 重庆 (chongqing)
- 林芝 (linzhi)
- 西昌 (xichang)
- 拉萨 (lasa)
- 绵竹 (mianzhu)

## 安装依赖

### 1. 创建虚拟环境

```bash
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

### 2. 安装依赖包

```bash
pip install -r requirements.txt
```

## 使用方法

### 基本使用

```bash
cd src
python weather_scraper.py
```

### 自定义年份范围

在 `weather_scraper.py` 文件的 `main()` 函数中修改 `year_start` 和 `year_end` 参数：

```python
df = scraper.scrape_cities(cities, year_start=2023, year_end=2025)
```

### 添加或修改城市

在 `main()` 函数中的 `cities` 列表中添加城市：

```python
cities = [
    {'name': '城市名称', 'pinyin': 'pinyin'},
    # ...
]
```

## 输出文件

运行完成后，会在 `output` 目录下生成以下文件：

1. **CSV文件**: `weather_data_YYYYMMDD_HHMMSS.csv`
   - UTF-8编码，兼容Excel
   - 包含完整的天气数据

2. **XLSX文件**: `weather_data_YYYYMMDD_HHMMSS.xlsx`
   - Excel格式
   - 自动调整列宽
   - 易于分析和可视化

3. **汇总文件**: `summary_YYYYMMDD_HHMMSS.txt`
   - 数据统计信息
   - 各城市记录数
   - 温度等数值统计

## 数据字段说明

| 字段 | 说明 | 示例 |
|------|------|------|
| 城市 | 城市名称 | 成都 |
| 日期 | 记录日期 | 2025-01-01 |
| 天气状况 | 白天/夜间天气 | 多云 / 晴 |
| 最高温度(°C) | 当日最高温度 | 16 |
| 最低温度(°C) | 当日最低温度 | 2 |
| 风力风向 | 风力和风向信息 | 北风 1-3级 |

## 日志文件

日志文件保存在 `logs/weather_scraper.log`，包含：
- 爬取进度信息
- 错误和警告信息
- 数据统计信息

## 断点续传

程序会自动保存爬取进度到 `data/progress.json`，如果程序中断，重新运行时会自动跳过已完成的城市。

如需重新爬取，删除该文件即可：
```bash
rm data/progress.json
```

## 注意事项

1. **遵守爬虫协议**: 程序已内置合理的请求延迟（1-2秒），请勿修改以免对目标网站造成压力
2. **网络连接**: 确保网络连接稳定，程序会自动重试失败的请求
3. **数据准确性**: 爬取的数据来源于网站，请以官方数据为准
4. **编码问题**: 输出的CSV文件使用UTF-8-BOM编码，Excel可直接打开

## 故障排除

### 问题1: 无法获取数据

**解决方案**: 
- 检查网络连接
- 确认目标网站是否可访问
- 查看日志文件了解详细错误信息

### 问题2: 数据不完整

**解决方案**:
- 删除 `data/progress.json` 重新爬取
- 检查日志文件中的警告信息
- 确认目标网站是否有该城市的历史数据

### 问题3: Excel打开CSV乱码

**解决方案**:
- 使用生成的XLSX文件
- 或在Excel中使用"数据"->"从文本"导入CSV，选择UTF-8编码

## 项目结构

```
.
├── src/
│   └── weather_scraper.py    # 主爬虫程序
├── data/
│   └── progress.json          # 进度记录（自动生成）
├── output/
│   ├── weather_data_*.csv     # CSV输出文件
│   ├── weather_data_*.xlsx    # XLSX输出文件
│   └── summary_*.txt          # 汇总报告
├── logs/
│   └── weather_scraper.log    # 日志文件
├── requirements.txt           # Python依赖
├── .gitignore                 # Git忽略文件
└── PROJECT_README.md          # 项目说明文档
```

## 技术栈

- **Python 3.12+**
- **requests**: HTTP请求库
- **BeautifulSoup4**: HTML解析
- **pandas**: 数据处理
- **openpyxl**: Excel文件生成
- **tqdm**: 进度条显示

## 许可证

本项目仅供学习和研究使用。使用本工具爬取数据时，请遵守目标网站的robots.txt协议和服务条款。

## 贡献

欢迎提交Issue和Pull Request！

## 联系方式

如有问题或建议，请通过GitHub Issue联系。
