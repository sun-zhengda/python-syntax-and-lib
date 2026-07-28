import requests
import json
from bs4 import BeautifulSoup

def muti_urls():
    urls = {'内蒙古':'http://www.northnews.cn/news/nmgnews/index.html',
            '旅游':'http://www.northnews.cn/tourist/index.html',
            '网视':'http://www.northnews.cn/video/index.html'}
    return urls

def classified_news(news_tag):
    urls = muti_urls()
    url = urls[news_tag]
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
    try:
       response = requests.get(url,headers=headers,timeout=10)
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

def save_data(news_tag,filename=None):
    news_list = classified_news(news_tag)
    if filename:
        pass
    else:
        filename = f"{news_tag}.json"
    with open(filename,'w',encoding='utf-8') as f:
        json.dump(news_list,f,ensure_ascii=False,indent=2)
    print(f"文件保存成功，文件名为{filename}")
    return True

def news_nums(news_tag):
    return len(classified_news(news_tag))

#主程序
# a = muti_urls()
# print(a['内蒙古'])

# print(classified_news('内蒙古'))
save_data('内蒙古')
# save_data('旅游')

# print(news_nums('网视'))