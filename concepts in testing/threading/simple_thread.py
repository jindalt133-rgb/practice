import threading
import time

# def worker(name, delay):
#     print(f"thread {name} started")

#     for i in range(3):
#         time.sleep(delay)
#         print(f"thread {name} - Count : {i+1}")
#     print (f"thread {name} finished")


# thread1= threading.Thread(target = worker , args = ('A',1))
# thread2 = threading.Thread(target= worker, args=('B', 0.5) )
# thread1.start()
# thread2.start()

# thread1.join()
# thread2.join()


'''-------------------------------via oops--------------------------------------'''

class MyThread(threading.Thread):
    def __init__(self,name,delay):
        super().__init__()
        self.name= name
        self.delay= delay
    def run(self):
        print(f"thread {self.name} started")
        for i in range(3):
            print (f"thread {self.name} - Count {i+1}" )
        print(f"thread {self.name} finished")

t1= MyThread("A",1)
t2= MyThread("B",1)

t1.start()
t2.start()
t1.join()
t2.join()



    