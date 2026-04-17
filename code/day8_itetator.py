class Counter:
    def __init__(self, n):
        self.n =n
        self.cur = 1
    
    def __iter__(self):
        return self

    def __next__(self):
        if self.cur > self.n:
            raise StopIteration
        val = self.cur
        self.cur += 1
        return val
    
for i in Counter(3):
    print(i)