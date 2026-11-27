import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# 准备一个空列表，用来装所有电影的数据
movies_data = []

# 伪装浏览器
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

# 循环爬取 10 页 (start=0, 25, 50...225)
for i in range(10):
    start_num = i * 25
    url = f'https://movie.douban.com/top250?start={start_num}'

    print(f"正在爬取第 {i + 1} 页...")
    response = requests.get(url, headers=headers)
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, 'html.parser')

    # 找到当前页所有的电影
    movie_list = soup.find_all('div', class_='item')

    for movie in movie_list:
        # 提取数据
        title = movie.find('span', class_='title').text
        rating = movie.find('span', class_='rating_num').text

        # 提取年份和国家（小心处理，有时候信息不全会报错）
        try:
            info = movie.find('p', class_='').text.strip()
            info_parts = info.split('/')
            year = info_parts[0].strip()
            country = info_parts[1].strip()
        except:
            year = "未知"
            country = "未知"

        # 提取一句话简介
        quote_tag = movie.find('span', class_='inq')
        quote = quote_tag.text if quote_tag else "无"

        # 把数据存成字典，加入列表
        movies_data.append({
            '电影名': title,
            '评分': float(rating),  # 转成小数方便后面算平均分
            '年份': year,
            '国家': country,
            '一句话简介': quote
        })

    # 每次爬完一页休息 2 秒，防止被封 IP
    time.sleep(2)

# 把列表转换成 pandas 的 DataFrame（表格）
df = pd.DataFrame(movies_data)

# 保存为 CSV 文件
df.to_csv('douban_top250.csv', index=False, encoding='utf-8-sig')
print(f"\\\\n爬取完成！共获取 {len(df)} 条数据，已保存到 douban_top250.csv 文件中。")