import requests
from bs4 import BeautifulSoup

def crawler():
    url = 'https://www.northnews.cn/'
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
    try:
       response = s.get(url,timeout=10)
       print(f"已爬取{url}网页内容，状态码：{response.status_code}")
       response.raise_for_status()
       response.encoding = 'utf-8'
       soup = BeautifulSoup(response.text,'html.parser')
       title = soup.find('title')
       content_soup = soup.find('html')
       content = content_soup.get_text(strip=True,separator='')
       print(f"获取网页前500字符：{content[:500]}")
       return title.text
    except Exception as e:
        print(f"发生错误：{e}")
        return None
    
if __name__ == '__main__':
    print(crawler())