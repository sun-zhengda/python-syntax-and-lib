# 第七部分-库的使用入门 作业说明
# 
# 本部分作业共4道题，从简单到复杂，帮助巩固以下知识点：
# - 使用import导入库
# - 使用内置库（math、datetime、random等）
# - 文件读写操作（open、read、write）
# - 使用第三方库（如已安装）
#
# 注意：本部分作业可以使用之前学过的所有知识
#
# ============================================================================
# 作业一：使用内置库 - 数学计算
# ============================================================================
#
# 任务描述：
# import math
# import random
# #1:
# radius = 2
# area = math.pi * radius**2
# print(area)
# #2:
# radius = 2
# circumference = 2 * math.pi * radius
# print(circumference)
# #3:
# num = 100
# print(math.sqrt(num))
# #4:
# num = 10
# power = 2
# print(math.pow(num,power))
# #5:
# print(random.randint(1,100))
# #6:
# l = [1,2,3,[5,6],{7,10}]
# print(random.sample(l,1))
# print(random.choice(l))
# 编写一个程序，使用math库完成以下任务：
# 1. 计算圆的面积（给定半径）
# 2. 计算圆的周长
# 3. 计算一个数的平方根
# 4. 计算一个数的幂
# 5. 使用random库生成随机数（1-100之间）
# 6. 使用random库从列表中随机选择一个元素
#
# 要求：
# - 使用import导入math和random库
# - 使用库中的函数进行计算
# - 输出结果
#
# ============================================================================
# 作业二：日期时间处理
# ============================================================================
#
# 任务描述：
# 编写一个程序，使用datetime库完成以下任务：
# 1. 获取当前日期和时间
# 2. 格式化显示日期和时间
# 3. 计算两个日期之间的天数差
# 4. 计算某个日期之后N天的日期
# 5. 显示今天是星期几
#
# import datetime
# #1:
# print(datetime.datetime.now())
# #2:
# now_time = datetime.datetime.now()
# print(now_time.strftime('%Y:%m:%d--%H:%M:%S'))
# #3:
# a = datetime.datetime(2024,5,20)
# b = datetime.datetime(2024,9,6)
# print(b-a)

# print(f'{(b-a).days} days')
# #4:
# b = datetime.datetime(2024,9,6)
# print(b + datetime.timedelta(days=-3))
# #5:
# now_time = datetime.datetime.now()
# print(now_time.strftime('%A'))
# # 要求：
# - 使用datetime库
# - 格式化日期输出
# - 进行日期计算
#
# ============================================================================
# 作业三：文件读写 - 学生信息管理
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现以下功能：
# 1. 创建一个学生信息列表（至少3个学生）
# 2. 将学生信息写入文件（每个学生一行，信息用逗号分隔）
# 3. 从文件读取学生信息
# 4. 解析并显示学生信息
# 5. 在文件末尾追加新学生信息
#
#1:
student_list = [['San Zhang',20,85,90,88],
                ['Si Li',19,92,88,90],
                ['Wu Wang',21,89,82,80]]
#2:
file_path = 'student_info.txt'
# with open(file_path,'w',encoding = 'utf-8') as f:
#     f.write('San Zhang,20,85,90,88\n')
#     f.write('Si Li,19,92,88,90\n')
#     f.write('Wu Wang,21,89,82,80\n')
##method 2:
# with open(file_path,'w',encoding='utf-8') as f:
#     for i in student_list:
#         f.write(f"{i[0]},{i[1]},{i[2]},{i[3]},{i[4]}\n")
# #3:
# with open(file_path,'r',encoding = 'utf-8') as f:
#     content = f.read()
#     print(content)
# #4:
# with open(file_path,'r',encoding = 'utf-8') as f:
#     result = f.readlines()
#     student_list2 = []
#     for i in result:
#         a = i.strip()
#         b = a.split(',')
#         student_list2.append(b)
#     print(student_list2)
# #5:
# new_student = [['Liu Zhao',19,88,89,90]]
# with open(file_path,'a',encoding = 'utf-8') as f:
#     f.write(f"{new_student[0][0]},{new_student[0][1]},{new_student[0][2]},{new_student[0][3]},{new_student[0][4]}\n")


# 要求：
# 文件格式示例：
# 张三,20,85,90,88
# 李四,19,92,88,90
#
# - 使用open()函数打开文件
# - 使用write()写入文件
# - 使用read()或readlines()读取文件
# - 处理文件编码（utf-8）
# - 使用with语句（推荐）或记得关闭文件
#
# ============================================================================
# 作业四：综合应用 - 随机抽奖系统
# ============================================================================
#
# 任务描述：
# 编写一个随机抽奖系统，实现以下功能：
# 1. 从文件读取参与者名单（每行一个名字）
# 2. 使用random库随机选择获奖者
# 3. 可以设置获奖人数
# 4. 将获奖名单写入文件
# 5. 显示获奖名单
#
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

a = random.choice(participants)
print(a)
#增加人数
input_var = input(f"please input total number:")
b = random.sample(participants,int(input_var))
print(b)
    
# 要求：
# - 使用文件读写
# - 使用random库
# - 处理文件不存在的情况
# - 添加适当的注释
#
# ============================================================================
# 提交要求
# ============================================================================
#
# 1. 每个作业创建一个独立的.py文件，命名为：作业一.py、作业二.py 等
# 2. 代码要符合Python代码规范（命名、缩进、注释等）
# 3. 确保代码可以正常运行
# 4. 完成后可以对照参考答案检查自己的代码
#
# 祝学习愉快！








