def read_file_safe(filename):
    try:
        with open(filename,'r',encoding='utf-8') as f:
            file = f.read()
            return file
    except FileNotFoundError:
        print("文件不存在")
        return None
    except PermissionError:
        print("权限不足")
        return None
    except UnicodeDecodeError:
        print("编码错误,请尝试使用其它编码")
        return None
    except Exception as e:
        print(f"未知错误：{e}")
        return None
    finally:
        print("结束进程")


def write_file_safe(filename,content):
    try:
        with open(filename,'w',encoding='utf-8') as f:
            f.write(content)
            return True
    except PermissionError:
        print("权限不足")
        return False
    except Exception as e:
        print(f"未知错误：{e}")
        return False    

def copy_file_safe(ori_file,tar_file):
    try:
        with open(ori_file,'r',encoding='utf-8') as f:
            content = f.read()
        with open(tar_file,'w',encoding='utf-8') as f:
            f.write(content)
        return True
    except FileNotFoundError:
        print("文件不存在")
        return False
    except PermissionError:
        print("权限不足")
        return False
    except UnicodeDecodeError:
        print("编码错误")
        return False
    except Exception as e:
        print(f"错误：{e}")
        return False


print(copy_file_safe('winner_list.txt','student_info.txt'))