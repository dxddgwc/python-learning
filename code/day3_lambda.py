x = 10
def foo():
	x = 20
	print(x)
foo()
print(x)

count = 0
def inc():
	global count
	count += 1
print(count)

def outer():
	x = 10
	def inner():
		nonlocal x
		x += 1
	inner()
	print(x)
outer()


def make_adder(n):
	def adder(x):
		return x + n
	return adder

add10 = make_adder(10)
print(add10(5))

nums = [1, 2, 3, 4]
evens = list(filter(lambda x: x %2 == 0, nums))
print(evens)
