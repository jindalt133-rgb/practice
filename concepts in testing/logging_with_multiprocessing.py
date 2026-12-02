import logging
import time
from multiprocessing import Process, Queue
from logging.handlers import QueueHandler, QueueListener

formatter = logging.Formatter(
    fmt='%(asctime)s | %(processName)-12s | %(levelname)-8s | %(message)s',
    datefmt='%H:%M:%S'
)

def worker(task_id, log_queue):
    logger = logging.getLogger(f"Worker-{task_id}")
    logger.setLevel(logging.INFO)
    
    queue_handler = QueueHandler(log_queue)
    logger.addHandler(queue_handler)
    
    logger.info(f"Worker started - Task {task_id}")
    time.sleep(1)
    logger.info(f"Processing data for task {task_id}")
    time.sleep(0.7)
    logger.warning(f"Task {task_id} almost completed")
    logger.info(f"Task {task_id} finished successfully")

if __name__ == "__main__":
    # Main logger setup
    logger = logging.getLogger("Main")
    logger.setLevel(logging.INFO)
    
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # Queue for logs
    log_queue = Queue(-1)
    
    # Listener with console handler
    listener = QueueListener(log_queue, console_handler)   # ← Important fix
    listener.start()

    logger.info("Main Process started")
    
    # Start worker processes
    processes = []
    for i in range(4):
        p = Process(target=worker, args=(i, log_queue), name=f"Worker-{i}")
        processes.append(p)
        p.start()

    for p in processes:
        p.join()

    logger.info("All processes finished")
    
    listener.stop()