
# 1:
# a = 3
# b = 4
# c = 5
# total = (a+b)*c
# print(total)



#2:
# number = -100
# if number > 0:
#     print("positive")
# elif number < 0 :
#     print("negative")
# else:
#     print("zero")



#3:
# N = 10
# for i in range(N):
#     print("hello world")



#4:
# N = 10
# # count = 0
# # for i in range(N+1):
# #     count += 1
# #     if i**3 == N :
# #        print(i)
# #        break
# # if count == N+1 :
# #    print('error')

# #4.2:
# i = 1
# while i**3 < N:
#     i += 1
# if i**3 == N:
#     print(i)
# else:
#     print('error')
  



#5:
# my_str = "abcdefg"
# # new_str = ""
# # i = 0
# # while i < len(my_str):
# #      if i%2 == 0:
# #         new_str = new_str + my_str[i]
# #      i += 1
# # print(new_str)

# #5.1:
# s = ''
# for i in range(0,len(my_str),2):
#     s += my_str[i]
# print(s)





#6:
# N = 1000
# lower = 0
# upper = 2000
# guess = (lower+upper)//2
# count = 1
# while guess != N:
#    count += 1
#    if guess > N:
#      upper = guess
#    if guess < N:
#      lower = guess
#    guess = (lower+upper)//2
# print(count)
# print(guess)




#7.1:
# def eval_quadratic(a,b,c,x):
#     return a*x**2 +b*x+c
# print(eval_quadratic(1,2,3,4))

#7.2:
# def two_quadratics(a1,b1,c1,x1,a2,b2,c2,x2):
#     quad1 = a1*x1**2 + b1*x1 + c1
#     quad2 = a2*x2**2 + b2*x2 + c2
#     print(quad1+quad2)
# two_quadratics(1,1,1,1,1,1,1,1)
# print(two_quadratics(1,1,1,1,1,1,1,1))




#8:
# def same_chars(s1,s2):
#     count = 0
#     for i in s1:
#         if i not in s2:
#             count += 1
#     for i in s2:
#         if i not in s1:
#             count += 1
#     if count == 0:
#        return True
#     else:
#        return False

# print(same_chars("abc", "cab"))  
# print(same_chars("abccc", "caaab"))
# print(same_chars("abcd", "cabaa"))
# print(same_chars("abcabc", "cabz"))






#9:
# def dot_product(tA,tB):
#     sum = 0
#     tlen = len(tA)
#     for i in range(len(tA)):
#         sum += tA[i]*tB[i]
#     return (tlen,sum)

# tA = (1,2,3)
# tB = (4,5,6)
# print(dot_product(tA,tB))




#11:
# def remove_and_sort(Lin,k):
#     if k >= len(Lin):
#        Lin.clear()
#     else:
#       for i in range(k):
#          del Lin[0]
#       print(Lin)
#       for k in range(len(Lin)):
#          for j in range(k+1,len(Lin)):
#              if Lin[k] > Lin[j]:
#                  (Lin[k],Lin[j])=(Lin[j],Lin[k])

# L = [1,6,3,10,7,218,64,91,32756,12312]
# k = 100
# remove_and_sort(L,k)
# print(L)

#11.1:
# def remove_and_sort(Lin,k):
#     if len(Lin) <= k :
#         Lin.clear()
#         return
#     for i in range(k):
#         del(Lin[0])
#     Lin.sort()
    
# L = [1,6,3,10,7,218,64,91,32756,12312]
# k = 2
# remove_and_sort(L,k)
# print(L)





#12:
# def count_sqrts(num_list):
#     count = 0
#     for i in num_list:
#         for j in num_list:
#             if i**2 == j:
#                count += 1
#     return count

# print(count_sqrts([3,4,2,1,9,25,24,625]))

#12--upgrade:
# for i in num_list:
#     if i*i in num_list:
#         count += 1




#13:
# def sum_str_lengths(L):
#     count = 0
#     for i in L:
#         if type(i) == str:
#             count += len(i)
#         elif type(i) == list:
#             count += sum_str_lengths(i)
#         else:
#             raise ValueError
#     return count

# # print(sum_str_lengths(['abcd',['e','fg']]))
# # print(sum_str_lengths([12,['e','fg']]))
# print(sum_str_lengths(['abcd',[3,'fg']]))





#14:
# def keys_with_value(aDict,target):
#     key_list = []
#     if target not in aDict.values():
#        return key_list
#     else:
#         for k,v in aDict.items():
#             if v == target:
#                 key_list += [k]
#         key_list.sort()
#         return key_list

# aDict = {1:2,2:4,5:2}
# target = 2
# print(keys_with_value(aDict,target))


# def all_positive(d):
#     all_list = []
#     for k,v in d.items():
#         count = 0
#         for i in v:
#            count += i
#         if count > 0:
#            all_list += [k]               # sum function can be used in list objects
#         else:
#             count = 0
#     all_list.sort()
#     return all_list

# d = {5:[2,-4],2:[1,2,3],1:[2]}
# print(all_positive(d))






#15:
# def recur_power(base,exp):
#     if exp == 0:
#        return 1
#     else:
#         return base * recur_power(base,exp-1)

# print(recur_power(2,5))




#16:
# def flatten(L):
#     L2 = []
#     for i in L:
#         if type(i) != list:
#             L2.append(i)
#         else:
#             L2.extend(flatten(i))               #L2.extend()
#     return L2

# L = [[1,4,[6],2],[[[3],2],4,5]]
# print(flatten(L))






#17:
# class Circle():
#     def __init__(self,radius):
#         self.radius = radius
#     def get_radius(self):
#         return self.radius
#     def set_radius(self,radius):
#         self.radius = radius
#     def get_area(self):
#         return 3.14*self.radius*self.radius
#     def equal(self,c):
#         return self.radius == c.radius
#     def bigger(self,c):
#         if self.radius >= c.radius:
#             return self
#         else:
#             return c
#     def __str__(self):
#         return f"Circle({self.radius})"

# a = Circle(3)
# print(a)
# # print(a.get_radius())
# # print(a.set_radius(5))
# # print(a.get_area())
# # print(a.equal(Circle(7)))
# # print(a.bigger(Circle(7)))







#18
# class Circle():
#     def __init__(self,radius):
#         self.radius = radius
#     def get_radius(self):
#         return self.radius
#     def __add__(self,c):
#         new_C = Circle(self.radius + c.radius)
#         return new_C
#     def __str__(self):
#         return f"A Circle's string representation is the radius {self.radius}"

# a = Circle(3)
# print(a)
# print(a.get_radius())
# print(a + Circle(7))






#19:
# class Container(object):
#     def __init__(self):
#         self.mylist = []
#     def size(self):
#         return len(self.mylist)
#     def add(self,elem):
#         self.mylist.append(elem)

# class Stack(Container):
#     def remove(self):
#         if len(self.mylist) == 0:
#            return None
#         else:
#             el = self.mylist[-1]         #lst.pop() :   delete the last element in lst, and return the last element 
#             del(self.mylist[-1])
#             return el

# # a = Container()
# # print(a)
# # print(a.size())
# # a.add(1)
# # print(a.size())

# b = Stack()
# b.add(1)
# b.add(2)
# print(b.size())
# print(b.remove())
# print(b.remove())
# print(b.remove())





#20:
# class Container(object):
#     def __init__(self):
#         self.mylist = []
#     def size(self):
#         return len(self.mylist)
#     def add(self,elem):
#         self.mylist.append(elem)

# class Queue(Container):
#     def remove(self):
#         if len(self.mylist) == 0:
#             return None
#         else:
#             el = self.mylist[0]             #lst.pop(0) : delete the element at the index 0 in lst, and return the element
#             del(self.mylist[0])
#             return el

# num1 = 11
# num2 = num1
# num1 = 22
# print(num1,num2)
# print(id(num1),id(num2))

# import time
# timestamp = time.time()
# print(timestamp)
# local_time = time.localtime()
# print(local_time)
# a = time.strftime('%Y-%m-%d %H:%M:%S',local_time)
# print(a)
# time.sleep(1)  #stop the program, do nothing

# import requests
# s = requests.Session()
# s.headers.update({"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"})
# response = s.get('https://jsonplaceholder.typicode.com/posts',timeout=10)
# print(type(response))