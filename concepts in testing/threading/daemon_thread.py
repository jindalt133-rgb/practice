import threading
import time

def normal_task():
    print(f"[{threading.current_thread().name}] Normal Thread Started")
    for i in range(5):
        time.sleep(1)
        print(f"[{threading.current_thread().name}] Normal thread working... {i+1}")
    print(f"[{threading.current_thread().name}] Normal Thread Finished")


def daemon_task():
    print(f"[{threading.current_thread().name}] Daemon Thread Started")
    for i in range(10):          # Runs longer intentionally
        time.sleep(0.7)
        print(f"[{threading.current_thread().name}] Daemon thread running in background... {i+1}")
    print(f"[{threading.current_thread().name}] Daemon Thread Finished")


if __name__ == "__main__":
    print(f"[{threading.current_thread().name}] Main Thread Started\n")

    # Normal (Non-Daemon) Thread
    t1 = threading.Thread(target=normal_task, name="NormalThread")

    # Daemon Thread
    t2 = threading.Thread(target=daemon_task, name="DaemonThread" , daemon=True)
   # ← Making it a Daemon Thread

    # Start both threads
    t1.start()
    t2.start()

    print(f"[{threading.current_thread().name}] Main thread has started both threads")
    print(f"[{threading.current_thread().name}] Main thread is now finishing...\n")

    # Main thread waits only for normal thread
    t1.join()

    print(f"\n[{threading.current_thread().name}] Main Thread Finished")
    print("Program is exiting...")
    print("→ Daemon thread will be killed automatically.")