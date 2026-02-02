#!/bin/bash

# 天气数据爬虫运行脚本

cd "$(dirname "$0")"

# 检查虚拟环境是否存在
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "安装/更新依赖包..."
pip install -q -r requirements.txt

# 创建必要的目录
mkdir -p src data output logs

# 运行爬虫
echo "开始爬取天气数据..."
python src/weather_scraper.py

echo ""
echo "爬取完成！请查看 output 目录中的文件。"

deactivate
