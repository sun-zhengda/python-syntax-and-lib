def safe_divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
        print("发生错误：除数为0")
        return None
    except TypeError:
        print("发生错误：参数不是数字")
        return None

def safe_power(a,b):
    try:
        return a**b
    except TypeError:
        print("发生错误：参数不是数字")
        return None