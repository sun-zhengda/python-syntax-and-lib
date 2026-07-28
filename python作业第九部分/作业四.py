import json

class StudentScoreManager(object):
    def __init__(self,file='scores.json'):
        self.file = file
        self.data = self.load_scores(file)
    def load_scores(self,file):
        try:
            with open(file,'r',encoding='utf-8') as f:
                score = json.load(f)
                return score
        except FileNotFoundError:
               print(f"您请求的{file}不存在")
               return []
        except PermissionError:
               print(f"无请求{file}权限")
               return []
        except UnicodeDecodeError:
             print(f"编码错误，尝试使用gbk方法编码")
             try:
                with open(file,'r',encoding='gbk') as f:
                   score = json.load(f)
                   return score
             except UnicodeDecodeError:
                  print(f"gbk方式无法编码文件{file}")
                  return []
        except Exception as e:
             print(f"其他错误：{e}")
             return []
    def save_scores(self,file):
         try:
              with open(file,'w',encoding='utf-8') as f:
                   json.dump(self.data,f,ensure_ascii=False,indent=2)
                   return True
         except PermissionError:
              print(f"无写入{file}权限")
              return False
         except OSError:
              print(f"写入{file}文件失败")
              return False
         except Exception as e:
              print(f"发生错误：{e}")
              return False
    def add_score(self,add_data):
        try:
           for student in add_data:
                if student['score'] > 100 or student['score'] < 0:
                     raise ValueError("请输入0-100范围的数字")
           self.data = self.data + add_data
           return True
        except ValueError as e:
             print(f"错误：{e}")
             return False
        except Exception as e:
             print(f"错误：{e}")
             return False
    def get_average(self):
         try:
            score_list = []
            for student in self.data:
                 score_list.append(student['score'])
            return sum(score_list)/len(score_list)
         except ZeroDivisionError:
              print("数据为空，无法计算平均值")
         except Exception as e:
              print(f"错误：{e}")
              return None
    def display_all(self):
         try:
            if len(self.data) == 0:
                 raise ValueError("数据为空，无成绩")
            for student in self.data:
                 print(f"{student['name']}:{student['score']}")
         except ValueError as e:
              print(e)
         except Exception as e:
              print(f"错误：{e}")
              return None

# data = [{'name':'zhangsan','score':99},{'name':'lisi','score':100}]
# a = StudentScoreManager(data)
# print(a.data)


# a.save_scores('student_scores.json')   

# a.get_average()

# a.display_all()

b = StudentScoreManager()
# b.display_all()
# b.save_scores('b.json') 
print(b.load_scores('student_scores.json'))