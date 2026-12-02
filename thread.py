import threading
import time

def thread_name(name):
    print(f"thread {name} starts")
    print(f"the thread_name thread:{threading.current_thread().name}")
    time.sleep(2)
    print(f"thread {name} executes")


if __name__=="__main__":
    print ("this is the first thread")
    print(f"the main thread:{threading.current_thread().name}")
    thread=threading.Thread(
        target= thread_name,
        args= (1,)
    )
    thread.start()
    thread.join()
    print("the thread execution is completed")

