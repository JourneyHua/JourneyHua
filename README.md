# Weather Data Scraper

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A Python web scraper for collecting historical weather data from Chinese cities.

[中文文档](README_CN.md) | [Detailed Documentation](PROJECT_README.md) | [Usage Guide](USAGE_GUIDE.md)

## Features

- ✅ Scrape historical weather data from multiple cities
- ✅ Export to CSV and XLSX formats  
- ✅ Automatic retry and error handling
- ✅ Progress tracking and resume capability
- ✅ Comprehensive logging
- ✅ Data deduplication and validation

## Quick Start

```bash
# Run the scraper
./run_scraper.sh
```

That's it! The script will automatically:
1. Create a virtual environment
2. Install dependencies
3. Run the scraper
4. Generate output files in the `output/` directory

## Supported Cities

- Chengdu (成都)
- Chongqing (重庆)
- Linzhi (林芝)
- Xichang (西昌)
- Lhasa (拉萨)
- Mianzhu (绵竹)

## Output

The scraper generates:
- **CSV file**: UTF-8 encoded data file
- **XLSX file**: Excel format with formatting
- **Summary report**: Statistics and overview

## Data Fields

| Field | Description | Type | Example |
|-------|-------------|------|---------|
| 城市 (City) | City name | String | 成都 |
| 日期 (Date) | Record date | Date | 2025-01-01 |
| 天气状况 (Weather) | Weather condition | String | 多云 / 晴 |
| 最高温度(°C) (High) | Highest temperature | Integer | 16 |
| 最低温度(°C) (Low) | Lowest temperature | Integer | 2 |
| 风力风向 (Wind) | Wind info | String | 北风 1-3级 |

## Requirements

- Python 3.8+
- Stable internet connection
- See `requirements.txt` for package dependencies

## Manual Installation

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# venv\Scripts\activate   # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python src/weather_scraper.py
```

## Configuration

Edit `src/weather_scraper.py` to customize:
- Cities to scrape
- Year range
- Output directory

## Project Structure

```
weather-scraper/
├── src/                    # Source code
│   ├── weather_scraper.py  # Main scraper
│   └── test_scraper.py     # Test script
├── output/                 # Output files
├── logs/                   # Log files
├── data/                   # Progress tracking
├── requirements.txt        # Dependencies
├── run_scraper.sh         # Run script
└── README.md              # This file
```

## License

MIT License - see [LICENSE](LICENSE) for details

## Documentation

- [中文完整文档 (Chinese Documentation)](README_CN.md)
- [Project Details](PROJECT_README.md)
- [Usage Guide](USAGE_GUIDE.md)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

Made with ❤️ for weather data enthusiasts
