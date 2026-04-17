def gen_numbers(n):
    for i in range(1, n + 1):
        yield i

for i in gen_numbers(5):
    print(i)

#Pythonic 写法
data = (i * 2 for i in range(1, 5))

for i in data:
    print(i)


def read_lines(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            yield line

for line in read_lines("./note/07）：生成器（Generator）.md"):
    print(line)
