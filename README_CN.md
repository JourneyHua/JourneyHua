# 天气数据爬虫项目 Weather Data Scraper

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

## 项目简介

这是一个功能完整的Python网页爬虫项目，专门用于从[天气后报网](https://www.tianqihoubao.com)爬取中国多个城市的历史天气数据。项目实现了数据提取、清洗、去重和导出等完整功能。

### 主要特性

✨ **功能完善**
- 支持批量爬取多个城市的历史天气数据
- 自动提取日期、温度、天气状况等详细信息
- 生成 CSV 和 XLSX 两种格式的输出文件
- 自动生成数据汇总报告

🛡️ **稳定可靠**
- 完善的错误处理和重试机制
- 自动断点续传，支持中断后继续
- 详细的日志记录，便于排查问题
- 遵守爬虫协议，合理设置请求延迟

📊 **数据质量**
- 自动数据去重和验证
- 统一的数据格式和编码
- 支持数据统计和分析

🎨 **易于使用**
- 一键运行脚本
- 清晰的项目文档
- 支持自定义配置

## 目标城市

项目默认爬取以下6个城市的天气数据（2024-2025年）：

- 🌤️ 成都 (chengdu)
- 🌦️ 重庆 (chongqing) 
- ⛅ 林芝 (linzhi)
- 🌥️ 西昌 (xichang)
- ☀️ 拉萨 (lasa)
- 🌤️ 绵竹 (mianzhu)

## 快速开始

### 环境要求

- Python 3.8 或更高版本
- 稳定的网络连接
- 约 50MB 磁盘空间

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd <project-directory>
```

2. **运行爬虫**
```bash
./run_scraper.sh
```

就这么简单！脚本会自动：
- 创建虚拟环境
- 安装依赖包
- 运行爬虫程序
- 生成输出文件

### 手动安装（可选）

如果prefer手动控制：

```bash
# 1. 创建虚拟环境
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行爬虫
python src/weather_scraper.py
```

## 项目结构

```
weather-scraper/
├── src/
│   ├── weather_scraper.py      # 主爬虫程序
│   └── test_scraper.py          # 测试脚本
├── output/                      # 输出文件目录
│   ├── weather_data_*.csv       # CSV格式数据
│   ├── weather_data_*.xlsx      # Excel格式数据
│   └── summary_*.txt            # 数据汇总报告
├── logs/
│   └── weather_scraper.log      # 运行日志
├── data/
│   └── progress.json            # 进度记录
├── requirements.txt             # Python依赖
├── run_scraper.sh               # 一键运行脚本
├── .gitignore                   # Git忽略文件
├── README.md                    # English README
├── README_CN.md                 # 中文说明（本文件）
├── PROJECT_README.md            # 详细项目文档
└── USAGE_GUIDE.md               # 使用指南
```

## 输出文件说明

### 1. CSV文件 (`weather_data_YYYYMMDD_HHMMSS.csv`)
- UTF-8-BOM 编码，Excel 可直接打开
- 包含完整的天气数据记录

### 2. Excel文件 (`weather_data_YYYYMMDD_HHMMSS.xlsx`)
- 自动调整列宽
- 格式化的表头
- 易于分析和可视化

### 3. 汇总报告 (`summary_YYYYMMDD_HHMMSS.txt`)
- 总记录数统计
- 各城市数据统计
- 温度等数值的描述性统计

## 数据字段

| 字段 | 说明 | 类型 | 示例 |
|:----:|:----:|:----:|:----:|
| 城市 | 城市名称 | 字符串 | 成都 |
| 日期 | 记录日期 | 日期 | 2025-01-01 |
| 天气状况 | 白天/夜间天气 | 字符串 | 多云 / 晴 |
| 最高温度(°C) | 当日最高温 | 整数 | 16 |
| 最低温度(°C) | 当日最低温 | 整数 | 2 |
| 风力风向 | 风力风向信息 | 字符串 | 北风 1-3级 |

## 高级功能

### 自定义城市列表

编辑 `src/weather_scraper.py`：

```python
cities = [
    {'name': '成都', 'pinyin': 'chengdu'},
    {'name': '上海', 'pinyin': 'shanghai'},  # 添加新城市
    # ...
]
```

### 修改年份范围

```python
df = scraper.scrape_cities(cities, year_start=2020, year_end=2025)
```

### 测试单个城市

```bash
python src/test_scraper.py
```

### 后台运行

```bash
nohup ./run_scraper.sh > scraper.log 2>&1 &
```

查看进度：
```bash
tail -f scraper.log
```

## 特色功能

### 🔄 断点续传
- 自动保存爬取进度到 `data/progress.json`
- 程序中断后重新运行会自动继续
- 删除进度文件可重新爬取

### 📝 详细日志
- 所有操作记录到 `logs/weather_scraper.log`
- 包含错误信息、警告和统计数据
- 便于问题诊断和性能优化

### 🔁 自动重试
- 网络请求失败自动重试（最多3次）
- 智能退避策略，避免过度请求
- 详细记录重试过程

### 🎯 数据验证
- 自动去除重复记录
- 数据格式验证
- 异常数据检测和记录

## 性能说明

### 预期性能
- 单个城市：约 2-5 分钟
- 6个城市（2年数据）：约 15-30 分钟
- 数据量：每个城市约 600-700 条记录

### 优化建议
- 确保网络连接稳定
- 避免高峰时段运行
- 可适当调整请求延迟（不推荐低于 1 秒）

## 常见问题

### Q: 爬取速度较慢？
**A:** 这是正常现象。程序设置了 1-2 秒的请求延迟以遵守爬虫协议。

### Q: 出现超时错误？
**A:** 程序会自动重试。如果持续失败，请检查网络连接或稍后再试。

### Q: Excel 打开 CSV 乱码？
**A:** 请使用生成的 XLSX 文件，或在 Excel 中选择 UTF-8 编码导入。

### Q: 如何重新爬取？
**A:** 删除 `data/progress.json` 文件，然后重新运行程序。

更多问题请查看 [USAGE_GUIDE.md](USAGE_GUIDE.md)

## 技术栈

- **Python 3.8+** - 编程语言
- **requests** - HTTP 请求库
- **BeautifulSoup4** - HTML 解析
- **pandas** - 数据处理和分析
- **openpyxl** - Excel 文件生成
- **tqdm** - 进度条显示

## 依赖包

详见 `requirements.txt`：
```
requests>=2.31.0
beautifulsoup4>=4.12.0
pandas>=2.0.0
openpyxl>=3.1.0
lxml>=4.9.0
tqdm>=4.65.0
```

## 数据使用示例

### Python pandas

```python
import pandas as pd

# 读取数据
df = pd.read_excel('output/weather_data_20250202_123456.xlsx')

# 查看基本信息
print(df.info())
print(df.describe())

# 筛选特定城市
chengdu = df[df['城市'] == '成都']

# 计算平均温度
df['平均温度'] = (df['最高温度(°C)'] + df['最低温度(°C)']) / 2

# 按月份统计
df['月份'] = pd.to_datetime(df['日期']).dt.month
monthly_avg = df.groupby(['城市', '月份'])['平均温度'].mean()
```

### 数据可视化

```python
import matplotlib.pyplot as plt
import seaborn as sns

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']

# 温度趋势图
plt.figure(figsize=(12, 6))
for city in df['城市'].unique():
    city_data = df[df['城市'] == city]
    plt.plot(city_data['日期'], city_data['最高温度(°C)'], label=city)
plt.xlabel('日期')
plt.ylabel('最高温度(°C)')
plt.title('各城市温度趋势')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## 注意事项

⚠️ **重要提示**

1. **合法使用**：本项目仅供学习研究使用
2. **遵守协议**：请遵守目标网站的 robots.txt 和服务条款
3. **数据准确性**：爬取的数据仅供参考，请以官方数据为准
4. **请求频率**：不要修改请求延迟参数，避免给服务器造成压力
5. **个人使用**：请勿用于商业目的或大规模数据采集

## 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 贡献

欢迎提交 Issue 和 Pull Request！

### 贡献指南
1. Fork 本项目
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 更新日志

### v1.0.0 (2025-02-02)
- ✨ 初始版本发布
- 🎯 支持 6 个城市的历史天气数据爬取
- 📊 生成 CSV 和 XLSX 格式输出
- 🔄 实现断点续传功能
- 📝 完善的日志记录
- 🛡️ 错误处理和自动重试

## 联系方式

如有问题或建议，请通过以下方式联系：

- 📧 Email: [提交 Issue](../../issues)
- 💬 Discussion: [GitHub Discussions](../../discussions)
- 🐛 Bug Report: [提交 Bug](../../issues/new)

## 致谢

感谢天气后报网提供的历史天气数据。

---

**⭐ 如果这个项目对你有帮助，欢迎 Star！**

Made with ❤️ by  [Your Name]
