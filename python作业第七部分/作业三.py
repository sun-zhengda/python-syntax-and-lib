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
with open(file_path,'w',encoding='utf-8') as f:
    for i in student_list:
        f.write(f"{i[0]},{i[1]},{i[2]},{i[3]},{i[4]}\n")
#3:
with open(file_path,'r',encoding = 'utf-8') as f:
    content = f.read()
    print(content)
#4:
with open(file_path,'r',encoding = 'utf-8') as f:
    result = f.readlines()
    student_list2 = []
    for i in result:
        a = i.strip()
        b = a.split(',')
        student_list2.append(b)
    print(student_list2)
#5:
new_student = [['Liu Zhao',19,88,89,90]]
with open(file_path,'a',encoding = 'utf-8') as f:
    f.write(f"{new_student[0][0]},{new_student[0][1]},{new_student[0][2]},{new_student[0][3]},{new_student[0][4]}\n")