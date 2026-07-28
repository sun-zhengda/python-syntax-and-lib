import requests
url = 'https://jsonplaceholder.typicode.com/posts'
data = {'userId':11,'title':'OKOK','body':'postsbody'}
response = requests.post(url,json=data,timeout=5)
print(f"状态码：{response.status_code}\n")
try:
    print(f"创建成功 {response.status_code}\n")
    created_post = response.json()
    print(f"响应数据：\n用户ID：{created_post['userId']}\n帖子标题：{created_post['title']}\n帖子内容：{created_post['body']}\n")


    if created_post.get('userId') == data['userId']:
        print(f"用户ID正确")
    else:
        print("用户ID不匹配\n")

    if created_post.get('title') == data['title']:
        print(f"用户标题正确")
    else:
        print("用户标题不匹配\n")

    if created_post.get('body') == data['body']:
        print(f"用户内容正确")
    else:
        print("用户内容不匹配")

except requests.exceptions.RequestException as e:
    print(f"请求出错：{e}")

except Exception as e:
    print(f"发生错误：{e}")
