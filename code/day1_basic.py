print("Hello, Python")
nums = [1, 2, 3, 4]
nums.append(5)
print(nums)

user = {
	"id" : 1,
	"name" : "ding",
	"age" : 18
}

print(user["name"]);

ids = {1, 2, 3, 3}
print(ids)

point = (10, 20)
x, y = point
print(x, y)

age = 20

if age >=18:
	print("adult")
else:
	print("child")

for i in range(1, 6):
	print(i)


#传统写法(不推荐)
result = []
for i in range(1, 6):
	result.append(i*2)

#Pythonic
result2 = [i * 2 for i in range(1, 6)]

print(result)
print(result2)
