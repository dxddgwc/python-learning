from functools import wraps

def good_logger(func):
	#关键点:告诉Python, wrapper其实就是func的“代理人”
	@wraps(func)
	def wrapper(*args, **kwargs):
		"""
		装饰器的包装函数，用于在被装饰函数执行前添加日志输出
		
		参数:
		*args: 将所有位置参数传递给被装饰的函数
		**kwargs: 将所有关键字参数传递给被装饰的函数
		
		返回值:
		返回被装饰函数的执行结果
		"""
		print(f"Log: Calling {func.__name__}")
		return func(*args, **kwargs)
	return wrapper

@good_logger
def good_calculate(x:int, y:int) -> int:
	""""这是一个执行加法的函数 """
	return x + y

print(f"good函数名: {good_calculate.__name__}")
print(f"good文档:   {good_calculate.__doc__}")
print(f"good注解:   {good_calculate.__annotations__}")

def bad_logger(func):
	def wrapper(*args, **kwargs):
		"""这是 Wrapper 的文档字符串"""
		print(f"Log: Calling {func.__name__}")
		return func(*args, **kwargs)
	return wrapper

@bad_logger
def calculate(x:int, y:int) -> int:
	""""这里是一个执行加法的函数 """
	return x + y

print(f"函数名: {calculate.__name__}")
print(f"文档:   {calculate.__doc__}")
print(f"注解:   {calculate.__annotations__}")