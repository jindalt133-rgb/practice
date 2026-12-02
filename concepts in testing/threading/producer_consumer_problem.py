# # import threading 
# # import time

# # buffer=[]
# # MAX_SIZE= 5
# # condition = threading.Condition()

# # def producer():
# #     global buffer
# #     for i in range(10):
# #         with condition:
# #             while len(buffer)== MAX_SIZE:
# #                 print("Buffer full, producer waiting")
# #                 condition.wait()
            
# #             buffer.append(i)
# #             print(f"Producer: {i}")
# #             condition.notify()
# #     time.sleep(1)

# # def consumer():
# #     global buffer
# #     for _ in range(10):
# #         with condition:
# #             while len(buffer)== 0:
# #                 print("Empty buffer")
# #                 condition.wait()
# #             item= buffer.pop(0)
# #             print(f"consumed: {item}")
# #             condition.notify()
# #     time.sleep(2)


# # t1= threading.Thread(target=producer)
# # t2= threading.Thread(target= consumer)
# # t1.start()
# # t2.start()

# # t1.join()
# # t2.join()

# import threading
# import time

# buffer = []
# MAX_SIZE = 5

# def producer():
#     for i in range(10):
#         if len(buffer) < MAX_SIZE:
#             buffer.append(i)
#             print(f"Produced: {i}")
#         else:
#             print("Buffer full (ignored)")
#         time.sleep(0.1)

# def consumer():
#     for _ in range(10):
#         if buffer:
#             item = buffer.pop(0)
#             print(f"Consumed: {item}")
#         else:
#             print("Buffer empty (error risk)")
#         time.sleep(0.2)

# t1 = threading.Thread(target=producer)
# t2 = threading.Thread(target=consumer)

# t1.start()
# t2.start()

# t1.join()
# t2.join()





'''---------------------------Solution----------------------------------------------'''

import threading 
import time 
from queue import Queue

q= Queue(maxsize=5)

def producer():
    for i in range(20):
        q.put(i)
        print(f"Produced: {i}")

    for _ in range(3):
        q.put(None)


def consumer(i):
    while True:
        item= q.get()

        if item is None:
            print(f"Consumer {i} exiting")
            break
        print(f"Consumer {i} processed {item}")
        time.sleep(1)

producer=[threading.Thread(target= producer)]
consumer= [threading.Thread(target= consumer, args=(i,)) for i in range(3)]
for p in producer +consumer:
    p.start()
for p in producer+consumer:
    p.join() 
