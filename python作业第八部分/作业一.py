import requests
url = 'https://jsonplaceholder.typicode.com/users'
response = requests.get(url,timeout=5)
print(response.status_code)
if response.status_code == 200:
   users = response.json()
   fr3_name_email=[]
   for user in users[:3]:
       content = {}
       content['name'] = user['name']
       content['email'] = user['email']
       fr3_name_email.append(content)
       print(fr3_name_email)
else:
    print(f"No response")

url2 = 'https://jsonplaceholder.typicode.com/users/1'
response2 = requests.get(url2,timeout=5)
response2.raise_for_status()
user1 = response2.json()
print(user1)