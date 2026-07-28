#---------------------part 1---------------------:
# def get_positive_int(num):
#     try:
#         if int(num)-float(num)==0 and num >= 1:
#             return num
#         else:
#             raise ValueError("请输入一个正整数")
#     except ValueError as e:
#         print(f"发生错误：{e}")
#     except KeyboardInterrupt:
#         print("用户终止，结束应用")

# def main():
#     while True:
#         choice = input(f"请输入正整数:")
#         if choice.isdigit() and int(choice)-float(choice) == 0 and float(choice)>=1:
#             print(get_positive_int(int(choice)))
#             break
#         else:
#             print("输入无效，请输入正整数")

# if __name__ == '__main__':
#     main()


#---------------------part 2---------------------:
# class AgeError(Exception):
#     def __init__(self,age,message='年龄超出0-100范围'):
#         self.age = age
#         self.message = message
#         super().__init__(self.message)
#     def __str__(self):
#         return f"{self.message}"

# def get_age(num):
#     try:
#       if num > 100 or num < 0:
#         raise AgeError(num)
#       else:
#         return num
#     except TypeError:
#        print("错误：输入内容非数字")
#     except AgeError as e:
#        print(f"错误：{e}")

# print(get_age('abc'))


#---------------------part 3---------------------:
# class ScoreError(Exception):
#     def __init__(self,score,message='请输入0-100以内的数字'):
#         self.score = score
#         self.message = message
#         super().__init__(self.message)
#     def __str__(self):
#         return f"{self.message}"


# def get_score(num):
#   try:
#     if not isinstance(num,(int,float)):
#         raise TypeError("请输入0-100以内的数字")
#     elif num > 100 or num < 0:
#         raise ScoreError(num)
#     else:
#         return num
#   except TypeError as e:
#       print(f"错误：{e}")
#   except ScoreError as e:
#       print(f"错误：{e}")

# print(get_score(200))