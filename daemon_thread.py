# #simple tread
# from threading import *
# import time
# def thread():
#     for i in range(5):
#         print("this is the non-daemon thread")
#         time.sleep(2)

# if __name__=="__main__":
#     T= Thread(target=thread)
#     T.start()
#     time.sleep(5)
#     print("main thread execution")
    

#Daemon Thread

from threading import *
import time
def thread():
    for i in range(5):
        print("this is the non-daemon thread")
        time.sleep(2)

if __name__=="__main__":
    T= Thread(target=thread)
    T.daemon = True  #setDaemon() is deprecated
    T.start()
    time.sleep(5)
    print("main thread execution")
    
