import requests
url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url,timeout=5)
response.raise_for_status()
posts = response.json()

print(f"帖子总数：{len(posts)}\n")

for i,post in enumerate(posts,1):
    if post['userId'] == 1:
        print(f"用户ID为1的第{i}个帖子：\n标题：{post['title']}\n内容：{post['body']}")

for i,post in enumerate(posts[:5],1):
    print(f"\n第{i}个帖子的标题：{post['title']}")


title_len = []
for post in posts:
    title_len.append(len(post['title']))
max_num = max(title_len)
max_index = title_len.index(max_num)
print(f"\n标题最长的帖子：\n用户ID：{posts[max_index]['userId']}\nid号：{posts[max_index]['id']}\n帖子标题：{posts[max_index]['title']}\n帖子内容：{posts[max_index]['body']}")



#遍历比较法：
# longest_title_post = posts[0]
# max_length = len(posts[0]['title'])
# for post in posts:
#     if len(post['title']) > max_length:
#         longest_title_post = post
#         max_length = len(post['title'])