# 天气数据爬虫使用指南

## 快速开始

### 方法 1: 使用运行脚本（推荐）

```bash
./run_scraper.sh
```

这个脚本会自动：
1. 创建虚拟环境（如果不存在）
2. 安装所有依赖包
3. 运行爬虫程序
4. 生成输出文件

###方法 2: 手动运行

```bash
# 1. 创建并激活虚拟环境
python3 -m venv venv
source venv/bin/activate

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行爬虫
python src/weather_scraper.py
```

## 配置说明

### 修改爬取城市

编辑 `src/weather_scraper.py` 文件中的 `main()` 函数：

```python
cities = [
    {'name': '成都', 'pinyin': 'chengdu'},
    {'name': '重庆', 'pinyin': 'chongqing'},
    # 添加更多城市...
]
```

### 修改年份范围

在 `main()` 函数中修改 `year_start` 和 `year_end`:

```python
df = scraper.scrape_cities(cities, year_start=2023, year_end=2025)
```

## 输出文件说明

程序运行完成后，会在 `output` 目录生成以下文件：

1. **weather_data_YYYYMMDD_HHMMSS.csv** - CSV格式数据
   - UTF-8-BOM 编码
   - 可直接用 Excel 打开

2. **weather_data_YYYYMMDD_HHMMSS.xlsx** - Excel格式数据
   - 自动调整列宽
   - 包含表头格式

3. **summary_YYYYMMDD_HHMMSS.txt** - 数据汇总报告
   - 总记录数
   - 各城市统计
   - 温度数据分析

## 数据字段

| 字段 | 说明 | 类型 | 示例 |
|------|------|------|------|
| 城市 | 城市名称 | 字符串 | 成都 |
| 日期 | 记录日期 (YYYY-MM-DD) | 字符串 | 2025-01-01 |
| 天气状况 | 白天/夜间天气描述 | 字符串 | 多云 / 晴 |
| 最高温度(°C) | 当日最高温度 | 整数 | 16 |
| 最低温度(°C) | 当日最低温度 | 整数 | 2 |
| 风力风向 | 风力和风向信息 | 字符串 | 北风 1-3级 |

## 断点续传

程序支持断点续传功能：

- 进度文件位置: `data/progress.json`
- 如果程序中断，重新运行会自动跳过已完成的城市
- 如需重新爬取所有数据，删除进度文件：
  ```bash
  rm data/progress.json
  ```

## 日志查看

### 实时日志
程序运行时的详细日志保存在：
- `logs/weather_scraper.log`

### 查看最新日志
```bash
tail -f logs/weather_scraper.log
```

## 常见问题

### Q1: 爬取速度较慢？
**A:** 这是正常现象。程序设置了合理的请求延迟（1-2秒）以遵守爬虫协议，避免给目标网站造成压力。

### Q2: 出现连接超时错误？
**A:** 
1. 检查网络连接是否正常
2. 程序会自动重试，一般会成功
3. 如果持续失败，可能是网络不稳定或目标网站暂时不可访问

### Q3: Excel 打开 CSV 文件乱码？
**A:** 
1. 优先使用 XLSX 文件
2. 或在 Excel 中使用"数据" -> "从文本/CSV"导入，选择 UTF-8 编码

### Q4: 某些城市没有数据？
**A:**
1. 检查城市拼音是否正确
2. 目标网站可能没有该城市的历史数据
3. 查看日志文件了解具体错误信息

### Q5: 如何爬取更多年份的数据？
**A:** 
编辑 `src/weather_scraper.py`，修改年份范围：
```python
df = scraper.scrape_cities(cities, year_start=2020, year_end=2025)
```

## 注意事项

1. **网络要求**: 需要稳定的网络连接
2. **时间要求**: 完整爬取 6 个城市的 2 年数据大约需要 10-30 分钟
3. **存储空间**: 确保有足够的磁盘空间存储输出文件
4. **遵守协议**: 请勿修改请求延迟参数，遵守网站爬虫协议

## 后台运行

如需在后台运行爬虫：

```bash
nohup ./run_scraper.sh > scraper.log 2>&1 &
```

查看进度：
```bash
tail -f scraper.log
```

停止后台进程：
```bash
# 查找进程ID
ps aux | grep weather_scraper

# 停止进程
kill <PID>
```

## 技术支持

如遇到问题：
1. 首先查看日志文件 `logs/weather_scraper.log`
2. 检查是否遵循了使用指南
3. 确认网络连接正常
4. 查看 GitHub Issues 或提交新的 Issue

## 高级用法

### 仅测试单个城市

编辑 `src/test_scraper.py` 并运行：
```bash
python src/test_scraper.py
```

### 自定义输出目录

修改 `src/weather_scraper.py` 中的 `save_to_files` 调用：
```python
scraper.save_to_files(df, output_dir='my_custom_directory')
```

### 数据分析

输出的 CSV/XLSX 文件可以直接用于：
- Excel 数据透视表分析
- Python pandas 数据分析
- 数据可视化（matplotlib, seaborn等）
- 数据库导入

## 示例代码

### 使用 pandas 读取数据

```python
import pandas as pd

# 读取 CSV
df = pd.read_csv('output/weather_data_20250202_123456.csv')

# 读取 XLSX
df = pd.read_excel('output/weather_data_20250202_123456.xlsx')

# 基本统计
print(df.describe())

# 筛选特定城市
chengdu_data = df[df['城市'] == '成都']

# 计算平均温度
df['平均温度'] = (df['最高温度(°C)'] + df['最低温度(°C)']) / 2
```

## 许可与免责声明

- 本工具仅供学习和研究使用
- 使用本工具时请遵守目标网站的服务条款
- 爬取的数据仅供参考，请以官方数据为准
- 作者不对数据准确性和使用后果负责
