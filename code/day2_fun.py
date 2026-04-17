def add(a, b):
    return a + b

print(add(1, 2))

def hello():
    print("hello")

f = hello
f()

def connect(host, port, timeout=5):
    print("connecting..." + host + ":" + str(port) + " timeout:" + str(timeout))

connect("localhost", 8080)
connect(host="localhost", port=8080, timeout=10)
connect("localhost", 3306, timeout=2)

def append_item(item, lst = []):
    lst.append(item)
    print(lst)
    return lst

#默认参数只在函数定义时执行一次。
def append_item2(item, lst = None):
    if lst is None:
        lst = []
    lst.append(item)
    print(lst)
    return lst

append_item(1)
append_item(2)

append_item2(1)
append_item2(2)

#可变参数：*args 和 **kwargs
# *args：不确定数量的位置参数
# **kwargs：不确定结构的配置参数
def demo(a, *args, **kwargs):
    print(a)
    print(args)
    print(kwargs)

demo(1, 2, 3, 4, name="tom", age=18, sex="male")

def calc(a, b):
    return a + b, a - b

x, y = calc(1, 2)
print(x, y)

def add(a: int, b: int) -> int:
    return a + b

print(add(100, 150))