import  time
from contextlib import contextmanager
def  work():
    time.sleep(2)
    print ('working...')
@contextmanager
def timer():
    start = time.time()
    print ('start...__enter__')
    yield
    print(time.time() - start)
    print ('end...__exit__')
    
with timer():
    work()


class Timer:
    def __enter__ (self):
        self.start = time.time()
        print('start...')
        return self
    
    def  __exit__(self, *args):
        self.end = time.time()
        self.interval = self.end - self.start
        print(f'interval: {self.interval}')




with  Timer():
    work()