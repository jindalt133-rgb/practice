# # queue commincation between processes
# from multiprocessing import Process, Queue

# def worker(q):
#     result=0
#     for i in range(100_000_000):
#         result+=i
    
#     q.put(result)
#     print("Inside the child process", result)

# if __name__=="__main__":
#     q=Queue()
#     p= Process(target= worker, args=(q,))
#     p.start()
#     p.join()

#     final_result= q.get()
#     print("recieved from child process", final_result)




'''------------pipe communication between processes----------------'''



from multiprocessing import Process, Pipe
def worker(conn):
    result= 42*100
    print("result from ")
    conn.send(result)
    conn.close()

if __name__ =="__main__":
    parent_conn, child_conn= Pipe()
    p= Process(target= worker, args=(child_conn,))
    p.start()
    p.join()
    result= parent_conn.recv()
    print("Value recieved from child",result)