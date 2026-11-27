# 豆瓣电影 Top250 数据爬取

## 项目简介
本项目使用 Python 编写，爬取豆瓣电影 Top250 榜单的电影数据，包含片名、评分、年份、国家以及一句话简介。

## 技术栈
* Python
* Requests (发送网络请求)
* BeautifulSoup4 (解析网页数据)
* Pandas (数据清洗与保存为 CSV)

## 文件说明
* `pacong.py`: 核心爬虫代码。
* `douban_top250.csv`: 爬取生成的 250 条电影数据表格。
