import requests
import json
from bs4 import BeautifulSoup
import time

class NorthNewsCrawler():
    def __init__(self,base_url,headers):
        self.url = base_url
        self.headers = headers
    def get_category_urls(self):
        urls = {'内蒙古':'http://www.northnews.cn/news/nmgnews/index.html',
            '旅游':'http://www.northnews.cn/tourist/index.html',
            '网视':'http://www.northnews.cn/video/index.html'}
        return urls
    def get_news_list(self,news_tag):
       urls = self.get_category_urls()
       url = urls[news_tag]
       try:
          response = requests.get(url,headers=self.headers,timeout=10)
          response.raise_for_status()
          response.encoding = 'utf-8'
          soup = BeautifulSoup(response.text,'html.parser')
          summarys = soup.find_all('div',class_='pic-summary')
          news_list=[]
          for summary in summarys:
              news_info={}
              title = summary.find('a',href=True)['title']
              title_url = summary.find('a',href=True)['href']
              if title_url.startswith('http'):
                  title_url = title_url
              elif title_url.startswith('/'):
                  title_url = 'https://www.northnews.cn' + title_url
              else:
                  continue
              time = summary.find('time')
              if time is None:
                  pass
              else:
                  time = time.text
              news_info['title'] = title
              news_info['url'] = title_url
              news_info['time'] = time
              if not any(new['title']==title for new in news_list):
                 news_list.append(news_info)
          return news_list
       except requests.exceptions.Timeout as e:
           print(f"请求超时：{e}")
           return None
       except requests.exceptions.ConnectionError as e:
           print(f"链接出错：{e}")
           return None
       except requests.exceptions.RequestException as e:
           print(f"请求出错：{e}")
           return None
       except Exception as e:
           print(f"发生错误：{e}")
           return None
    def get_news_content(self,url):
        try:
            response = requests.get(url,headers=self.headers,timeout=10)
            response.raise_for_status()
            response.encoding = 'utf-8'
            soup = BeautifulSoup(response.text,'html.parser')
            contents_soup = soup.find('div',class_='article-content')
            if contents_soup:
               contents = contents_soup.get_text(strip=True,separator='')
            else:
               contents = None
            return contents
        except Exception as e:
            print(f"发生错误：{e}")
            return None
    def crawl_category(self,news_tag):
      try:
        news_list = self.get_news_list(news_tag)
        all_news = []
        for news in news_list:
            content = self.get_news_content(news['url'])
            if content:
                news['content'] = content
                all_news.append(news)
            else:
                continue
            time.sleep(0.5)
        return all_news
      except Exception as e:
          print(f"发生错误：{e}")
    def crawl_all_categories(self):
      try:
        urls = self.get_category_urls()
        all_categories = {}
        for news_tag,url in urls.items():
            all_news = self.crawl_category(news_tag)
            all_categories[news_tag] = all_news
        return all_categories
      except Exception as e:
          print(f"发生错误：{e}")
    def save_data(self,data,filename='data.json'):
        with open(filename,'w',encoding='utf-8') as f:
            json.dump(data,f,ensure_ascii=False,indent=2)
        print(f"文件保存成功")

#主程序：
if __name__ =='__main__':
  base_url = 'https://www.northnews.cn/'
  headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
  a = NorthNewsCrawler(base_url,headers)
  # url = 'https://www.northnews.cn/news/2026/0515/2494607.html'
  # print(a.get_news_content(url))
  print(a.crawl_category('内蒙古'))