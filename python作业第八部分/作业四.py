import requests
base_url = 'https://jsonplaceholder.typicode.com'

def get_all_users():
    user_url = f"{base_url}/users"
    try:
       response = requests.get(user_url,timeout=5)
       response.raise_for_status()
       users = response.json()
       print("获取以下用户：")
       for i,user in enumerate(users,1):
           print(f"{i}.{user['username']}")
    except requests.exceptions.RequestException as e:
        print(f"请求错误：{e}")
    except Exception as e:
        print(f"发生错误：{e}")


def get_user(id):
    id_url = f"{base_url}/users/{id}"
    try:
        response = requests.get(id_url,timeout=5)
        response.raise_for_status()
        user = response.json()
        print(f"获取成功\n")
        print(f"用户ID：{user['id']}")
        print(f"用户姓名：{user['name']}")
        print(f"用户邮箱：{user['email']}")
        print(f"用户住址：{user['address']['city']} {user['address']['street']} {user['address']['suite']}")
        print(f"电话：{user['phone']}")
    except requests.exceptions.RequestException as e:
        print(f"\n请求出错：{e}")
    except Exception as e:
        print(f"\n发生错误：{e}")


def get_all_posts():
    posts_url = f"{base_url}/posts"
    try:
        response = requests.get(posts_url,timeout=5)
        response.raise_for_status()
        posts = response.json()
        print(f"帖子获取成功\n")
        for i,post in enumerate(posts,1):
            print(f"{i}.{post['title']}")
    except requests.exceptions.RequestException as e:
        print(f"请求错误：{e}")
    except Exception as e:
        print(f"发生错误：{e}")


def get_posts_by_user(userId):
    posts_url = f"{base_url}/posts"
    try:
        response = requests.get(posts_url,timeout=5)
        response.raise_for_status()
        posts = response.json()
        print(f"获取ID为{userId}的用户的帖子：\n")
        for i,post in enumerate(posts,1):
            if post['userId'] == userId:
                print(f"{i}.{post['title']}")
    except requests.exceptions.RequestException as e:
        print(f"请求错误：{e}")
    except Exception as e:
        print(f"发生错误：{e}")

def main():
    print(f"欢迎使用小程序：")
    print(f"选择1.获取所有用户")
    print(f"选择2.获取指定用户信息")
    print(f"选择3.获取所有帖子")
    print(f"选择4.获取指定用户的帖子")
    print(f"选择5.退出")
    try:
      while True:
       choice = input(f"选择何种功能:")
       if choice == '5':
          print("感谢使用")
          break
       elif choice == '1':
          get_all_users()
       elif choice == '2':
          id = input(f"请输入用户ID:")
          get_user(id)
       elif choice == '3':
          get_all_posts()
       elif choice == '4':
          userId = input(f"请输入用户ID:")
          get_posts_by_user(int(userId))
       else:
          print(f"无效输入，请输入1-5的整数")
    except Exception as e:
        print(f"发生错误{e}")

if __name__ == '__main__':
    main()

