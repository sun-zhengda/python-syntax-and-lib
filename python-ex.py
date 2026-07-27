#your code here


#def div_by(n,d):
#  return n%d == 0
#print(div_by(10,3))
#print(div_by(195,13))



#def bisection_root(x):
#   epsilon = 0.01
#   low=0
#   high=x
#   ans = (high+low)/2.0
#   while abs(ans**2 - x) >= epsilon:
#      if ans**2 < x:
#         low=ans
#      else:
#         high=ans
#      ans=(high + low)/2.0
#  return ans

#def count_nums_with_sqrt_close_to (n,epsilon):
#   """n is an int >2
#      epsilon is a positive number < 1"""
#   counts=0
#   for i in range(4,(n+2)*(n+2)):
#      if n-epsilon < bisection_root(i) < n+epsilon :
#         counts += 1
#         print(i)
#   return counts
#print(count_nums_with_sqrt_close_to(10,0.1))




#def calc(op,x,y):
#   return op(x,y)

#def div(a,b):
#   if b != 0 :
#      return a/b
#   print("Denom was 0.")
#res = calc(div,2,0)
#print(res)




#def is_even(x):
#   return x%2==0
#def apply(criteria,n):
#   count = 0
#   for i in range(n+1):
#      if criteria(i):
#         count += 1
#         print(i)
#   return count
#how_many = apply(is_even,10)
#print(how_many)



#print((lambda x: x%2==0)(8))



#def char_counts(s):
#    vowels = "aeiou"
#    v=0
#   c=0
#    for i in s:
#        if i in vowels:
#           v += 1
#        else:
#           c +=1
#    return (v,c)
#print(char_counts("heyboy"))



#def mean(args):
#    tot=0
#    for a in args:
#        tot += a
#    return tot/len(args)
#print(mean((6,9,10)))



#def sum_and_prod(L):
#    sum=0
#    prod=1
#    for i in L:
#       sum+=i
#       prod*=i
#    return (sum,prod)
#print(sum_and_prod([2,5,10,8]))



#def make_ordered_list(n):
#    mylist=[]
#    for i in range(n+1):
#        mylist.append(i)
#    return mylist
#print(make_ordered_list(10))



#def remove_elem(L,e):
#    newL=[]
#    for i in L:
#        if i != e:
#            newL.append(i)
#    return newL
#L=[1,2,2,2]
#print(remove_elem(L,1))


#def count_words(sen):
#    A=sen.split(" ")
#    count=0
#    for i in A:
#        count += len(i)
#    return count
#print(count_words("Hello it's me"))

#def count_words(sen):
#    A=sen.split(" ")
#    A.sort()
#    return A
#print(count_words("look at this photograph"))



#def remove_all(L,e):
#    Lnew=L[:]
#    L.clear()
#    for i in Lnew:
#       if i != e:
#            L.append(i)
#Lin=[1,2,2,2]
#remove_all(Lin,1)
#print(Lin)


#def pairwise_div(Lnum,Ldenom):
#    assert len(Lnum) == len(Ldenom) and len(Lnum) != 0 , 'something is wrong in your list'
#    L=[]
#    for i in range(len(Lnum)):
#        try:
#            x = Lnum[i]/Ldenom[i]  #L = [Lnum[i]/Ldenom[i] for i in range(len(Lnum))
#            L.append(x)
#        except:
#            raise ValueError("denominators have 0")
#    return L

#L3=[4,5,6]
#L4=[1,0,3]
#print(pairwise_div(L3,L4))




#def find_grades(grades,students):
#    list_stu = []
#    for i in students:
#        list_stu.append(grades[i])
#    return list_stu

#d={'Ana':'B','Matt':'C','John':'B','Katy':'A'}
#print(find_grades(d,['Matt','Katy']))



#def find_in_L(Ld,k):
#    for i in Ld:
#      print(i)
#      if int(k) in i:
#         return True
#    return False

#d1 = {1:2,3:4,5:6}
#d2 = {2:4,4:6}
#d3 = {1:1,3:9,4:16,5:25}
#print(find_in_L([d1,d2,d3],2))
#print(find_in_L([d1,d2,d3],25))




#def count_matches(d):
#    count=0
#    for k,v in d.items():
#        if k==v:
#            count += 1
#    return count

#d={1:2,3:4,5:6}
#print(count_matches(d))
#d={1:2,'a':'a',5:5}
#print(count_matches(d))



#def power_recur(n,p):
#   if p==0 :
#       return 1
#   elif p==1 :
#       return n
#   else:
#       return n*power_recur(n,p-1)

#print(power_recur(0,3))



#def score_count(x,d):
#    if x in d:
#        return d[x]
#    else:
#        ans = score_count(x-1,d) + score_count(x-2,d) + score_count(x-3,d)
#        d[x]=ans
#        return ans

#d={1:1,2:2,3:3}
#print(score_count(5,d))




#def total_len_recur(L):
#    if len(L) == 1:
#        return len(L[0])
#    else:
#        return len(L[0])+total_len_recur(L[1:])

#test=['ab','c','defgh']
#print(total_len_recur(test))




#def in_lists_of_list(L,e):
#    if len(L)==1:
#        return e in L[0]
#   elif e in L[0]:
#        return True
#    else:
#        return in_lists_of_list(L[1:],e)

#test = [[1,2],[3,4],[5,6,7]]
#print(in_lists_of_list(test,0))




#class SimpleFraction(object):
#    def __init__(self,num,denom):
#        self.num = num
#        self.denom = denom
#    def get_inverse(self):
#        return self.denom/self.num
#    def invert(self):
#        (self.num,self.denom)=(self.denom,self.num)

#f1 = SimpleFraction(3,4)
#print(f1.num,f1.denom)
#print(f1.get_inverse())
#f1.invert()
#print(f1.num,f1.denom)




#class Fraction(object):
#    def __init__(self,num,denom):
#        self.num = num
#        self.denom = denom
#    def __str__(self):
#        if self.denom == 1:
#            return str(self.num)
#        else:
#            return f"{self.num}/{self.denom}"

#a = Fraction(1,4)
#b = Fraction(3,1)
#print(a)
#print(b)



#class Animal(object):
#    def __init__(self,age):
#        self.age=age
#        self.name=None
#    def __str__(self):
#        return "animal:"+str(self.name)+":"+str(self.age)
#    def get_age(self):
#        return self.age
#    def get_name(self):
#        return self.name
#    def set_age(self,newage):
#        self.age = newage
#    def set_name(self,newname=""):
#        self.name = newname

#def make_animals(L1,L2):
#    l=[]
#    for i in range(len(L1)):
#        a=Animal(L1[i])
#        a.name = L2[i]
#        l = l+[a]
#    return l

#L1=[2,5,1]
#L2=["blobfish","crazyant","parafox"]
#animals = make_animals(L1,L2)
#print(animals)
#for i in animals:
#    print(i)





# class Animal(object):
#    def __init__(self,age):
#        self.age=age
#         self.name=None
#     def __str__(self):
#         return "animal:"+str(self.name)+":"+str(self.age)
#     def get_age(self):
#         return self.age
#     def get_name(self):
#         return self.name
#     def set_age(self,newage):
#         self.age = newage
#     def set_name(self,newname=""):
#         self.name = newname

# class Cat(Animal):
#     def speak(self):
#         print("meow")
#     def __str__(self):
#         return "cat:"+str(self.name)+":"+str(self.age)

# class Person(Animal):
#     def __init__(self,name,age):
#         Animal.__init__(self,age)
#         self.set_name(name)
#         self.friends = []
#     def get_friends(self):
#         return self.friends.copy()
#     def speak(self):
#         print("Hello")
#     def add_friends(self,fname):
#         if fname not in self.friends:
#             self.friends.append(fname)
#     def age_diff(self,other):
#         diff = self.age - other.age
#         print(abs(diff),"year difference")
#     def __str__(self):
#         return "person:"+str(self.name)+":"+str(self.age)

# def make_pets(d):
#     for k,v in d.items():
#         print(f"{k.get_name()}:{v.get_name()}")


# p1 = Person("ana",86)
# p2 = Person("james",7)
# c1 = Cat(1)
# c1.set_name("furball")
# c2 = Cat(1)
# c2.set_name("fluffsphere")
# d = {p1:c1,p2:c2}
# make_pets(d)





# from dateutil import parser                  #python -m pip install python-dateutil
# start = "2019.9.30 12:00PM"
# end = "2019.10.01 12:00PM"
# start_date = parser.parse(start)
# end_date = parser.parse(end)
# print(start_date)
# d= end_date - start_date
# print(d.total_seconds())




#import time
#t0 = time.time()
#t0 = time.perf_counter()   #more accurate timer, meaningful when used to get a time diff

# import matplotlib as plt   # a new variable name--plt
# print(plt.__version__)





# import matplotlib.pyplot as plo

# nVals = []
# linear = []
# quadratic = []
# cubic = []
# exponential = []

# for n in range(0,30):
#     nVals.append(n)
#     linear.append(n)
#     quadratic.append(n**2)
#     cubic.append(n**3)
#     exponential.append(1.5**n)

# plo.figure("linear")
# plo.plot(nVals,linear)
# plo.scatter(nVals,linear)
# plo.figure("cub")
# plo.plot(nVals,cubic)
# plo.show()

# L=[1,5,6,4,3,2]
# L1=[1,25,36,16,9,4]
# plo.plot(L,L1)
# plo.scatter(L,L1)
# plo.show()






# import matplotlib.pyplot as plt

# months = range(1,13,1)
# temps = [28,32,39,48,59,68,75,73,66,54,45,34]
# phoenix = [54,57,61,68,77,86,91,90,84,73,61,54]

# plt.plot(months,temps,'.b:',label="Boston")     #linewidth = 20
# plt.plot(months,phoenix,'or--',label='Phoenix')   #'r--'  ==  color = 'r' , linestyle = '--'
# plt.legend(loc='best')
# plt.title('Ave.Temp in Boston')
# plt.xlabel('Month')
# plt.ylabel('Degree F')
# # plt.xlim(1,12)
# plt.xticks((1,2,3,4,5,6,7,8,9,10,11,12),
#               ('Jan','Feb','Mar','Apr','May','Jun',\
#               'Jul','Aug','Sep','Oct','Nov','Dec'))
# plt.grid()
# plt.show()

#plt.subplot(2,2,1)  #2 rows, 2 columns, the 1st one is in operation
#plt.semilogy()    #use log scale on y axis
# 'tab'--'\t'
#plt.hist(firstdigits,bins=9)  #create a histogram
#plt.bar(temps,ans)



# def getUSPop(fileName):
#     inFile = open(fileName,'r')
#     dates,pops = [], []
#     for l in inFile:
#         line = ''
#         for c in l:
#             if c in '0123456789 ':
#                 line += c
#         line = line.split(' ')
#         dates.append(int(line[0]))
#         pops.append(int(line[1]))
#     return dates,pops



# a = [1,2,3,4]
# b = [10,11,12,13]
# output = []
# for k,v in zip(a,b):
#     output.append(k+v)
# print(output)


# import numpy as np

# a = np.arange(25).reshape(5,5)

# # b = np.array([3,-1,-2,4,-6,8])
# # print(b[b<0])
# # negative = b<0
# # print(negative)

# # b[b<0] = 0

# #bitwise operator: &(and)  |(or)  ~(not)
# #binary operator: and or not

# # print((b>3)&(b<8))

# # print(a[a%3==0])

# # print(np.where(a%3==0,a,np.nan))

# print(a.sum())
# print(a.sum(axis=0))   #the axis 0 will be collasped

# import pandas as pd
# df = pd.read_csv('survey_results_public.csv')
# df
                         #python -m jupyter lab




# import numpy as np
# a = np.arange(1,5)**3
# print(a.dtype)
# a = np.array([1,2,3,4,5],dtype=float)   #dtype=float / dtype='float64'
#b = np.ones((2,3),dtype='',order='')
#c = np.zeros((2,3))
#d = np.full((2,3),520)
#e = np.ones_like(d)           #zeros_like       #full_like(d,5)


# a = np.random.randn()  #standard normal distribution
# ab = np.random.rand()  #0-1 float, uniform distribution
# abc = np.random.randint(1,10,(2,3))  #int interval [0,9] , shape(2,3)
# abcd = np.random.random()  #float interval[0.0 , 1.0]
#abcde = np.random.choice(5,(2,3)) #int range(0,5),shape(2,3)
#abcdef = np.random.choice([0,1,2,3,7],(2,3))
# b = np.random.randn(3)
# c = np.random.randn(3,2)
# d = np.round(c,2)
# e = c.flatten()
# np.random.shuffle(x)  #x:array, shuffled by axis=0
##permutation function does not change the original array, compared with shuffle function
# f = np.random.normal(1,10,(2,3))   #mean,variance,shape
# g = np.random.uniform(1,10,(2,3))
# a.transpose()    #only 2 dim   or a.T
# a.swapaxes(0,2)     #higher dim


# a = np.array([[1,3,6],[9,3,2],[1,4,3]])
# np.where(a>3,520,1314)
# (a>3).sum()     #counts for how many numbers >3
# (a>3).any()
# (a>3).all()

#np.isin(a,[2,3,5],invert=True)

