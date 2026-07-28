#1:
import random
parti = ['San Zhang','Si Li','Wu Wang','Liu Zhao']
file_path = 'participant_file.txt'
with open(file_path,'w',encoding='utf-8') as f:
    for i in parti:
        f.write(f"{i}\n")

with open(file_path,'r',encoding='utf-8') as f:
    read = f.readlines()
    participants = []
    for i in read:
        a = i.strip()
        participants.append(a)
#2:
a = random.choice(participants)
print(a)
#3:增加人数
input_var = input(f"please input total number:")
nums = int(input_var)
if nums > len(participants) or nums < 0:
    print("The number cannot exceed the total limit, which is set as the maximum number.")
    nums = len(participants)

winner_list = random.sample(participants,nums)
#4:
file_path = 'winner_list.txt'
with open(file_path,'w',encoding = 'utf-8') as f:
    for i in winner_list:
        f.write(f"{i}\n")
#5:
with open(file_path,'r',encoding='utf-8') as f:
    winners = f.read()
    print(winners)