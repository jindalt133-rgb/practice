import logging
from functools import wraps
import time

logging.basicConfig(

    level=logging.INFO,
    filename="logger.log",
    format="%(asctime)s - %(levelname)s - %(message)s"
)



def log_test(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logging.info(f"START TEST: {func.__name__}")
        try:
            result = func(*args, **kwargs)
            logging.info(f"PASS: {func.__name__}")
            return result
        except Exception as e:
            logging.error(f"FAIL: {func.__name__} | Error: {e}")
            raise
        finally:
            logging.info(f"END TEST: {func.__name__}")
    return wrapper




def time_calculator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start=time.time()
        print(f"START TIME:{start}")
        result= func(*args, **kwargs)
        end=time.time()
        print(f"END TIME:{end}")
        print("Total Time:", end- start)
        return result
    return wrapper