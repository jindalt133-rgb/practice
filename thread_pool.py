from concurrent.futures import ThreadPoolExecutor
import threading
import time

def task(task_id):
    print(f"Task {task_id} executed by {threading.current_thread().name}")
    time.sleep(1)  # Simulate work

# 3 threads ka pool banaya
with ThreadPoolExecutor(max_workers=3) as pool:
    for i in range(6): # no of task=6
        pool.submit(task, i+1)

print("All tasks submitted!")