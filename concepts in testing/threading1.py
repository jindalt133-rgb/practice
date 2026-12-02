# import time
# from multiprocessing import Pool, cpu_count

# def compute(n):
#     count = 0
#     for i in range(100_000_000):
#         count += i * i
#     return count

# def run_test(processes):
#     print(f"\nRunning with {processes} process(es)...")

#     start = time.time()

#     TASKS = 32
#     with Pool(processes=processes) as p:
#         p.map(compute, range(TASKS))

#     end = time.time()
#     print(f"Time taken: {end - start:.2f} seconds")
#     return end - start


# if __name__ == "__main__":   # 🔥 THIS LINE IS CRITICAL
#     print(f"CPU cores available: {cpu_count()}")

#     t1 = run_test(1)
#     t8 = run_test(8)

#     print("\n--- Speedup ---")
#     print(f"Speedup: {t1 / t8:.2f}x")




from multiprocessing import Process
import time

x = 10   # Variable in parent process
''' -------process 1'''
def worker():
    global x
    x = 999          # Change in child process
    print("Inside child process, x =", x)

if __name__ == "__main__":
    p = Process(target=worker)
    p.start()
    p.join()
    
    print("In parent process, x =", x)   # Still 10, not 999