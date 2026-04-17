def log(func):
    def wrapper():
        print('start')
        func()
        print('end')
    return wrapper
# def work():
#     print('working...')

# work = log(work)
# work()

@log
def work():
    print('working2...')
work()

def log_max(func):
    def wrapper(*args, **kwargs):
        print("before")
        result = func(*args, **kwargs)
        print("after")
        return result
    return wrapper

def work_max(*args, **kwargs):
    print("working_max...start")
    print(args)
    print(kwargs)
    print("working_max...End")
    return "success"


work_max = log_max(work_max)
ret = work_max(1, 2, 3, name="tom", age=18)
print(ret)