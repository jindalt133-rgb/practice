from threading import *
import time

class Mythread(Thread):
    def __init__(self,id, name):
        Thread.__init__(self)
        self.id=id
        self.name=name

    def run(self):
        for i in range(1,3):
            print(f"id:{self.id}, name {self.name} , {i}is running")
            time.sleep(2)
    
if __name__=="__main__":
    thread1=Mythread(1,"Thread1")
    thread2=Mythread(2,"Thread2")

    thread1.start()
    thread2.start()


