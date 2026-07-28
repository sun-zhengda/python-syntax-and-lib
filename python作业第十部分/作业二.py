import requests
import json
from bs4 import BeautifulSoup

def crawler():
    url = 'https://www.northnews.cn/'
    s = requests.Session()
    s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
    try:
       response = s.get(url,timeout=10)
       response.raise_for_status()
       print(f"响应成功，状态码：{response.status_code}")
       response.encoding = 'utf-8'
       soup = BeautifulSoup(response.text,'html.parser')
       all_titles = soup.find_all('a',target='_blank')
       news_list = []
       for title in all_titles:
           if len(title.text)>6:
               news={}
               news['title'] = title.text
               news['href'] = title['href']
               news_list.append(news)
       print(f"已爬取所有新闻标题与链接")
       for i,news in enumerate(news_list[:10],1):
           print(f"\n第{i}篇新闻：\n标题：{news['title']}\n链接：{news['href']}")
       print("将文件保存至json文件...\n")
       with open('northnews.json','w',encoding='utf-8') as f:
           json.dump(news_list[:-5],f,ensure_ascii=False,indent=2)
       return news_list
    except requests.exceptions.Timeout as e:
        print(f"请求超时：{e}")
        return None
    except requests.exceptions.ConnectionError as e:
        print(f"连接错误：{e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"请求错误：{e}")
        return None
    except Exception as e:
        print(f"发生错误：{e}")
        return None      

if __name__ == '__main__':
    crawler()


#if href.startwith('/'):
#    href = 'https://www.northnews.cn'+href
# elif href.startwith('http'):
#    href = href
# else:
#    print("无效链接") 
