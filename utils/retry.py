# utils/retry.py
import time, logging
from functools import wraps

def retry(retries=3, delay=2):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, retries + 1):
                try:
                    logging.info(f"Attempt {attempt} for {func.__name__}")
                    return func(*args, **kwargs)
                except Exception as e:
                    logging.warning(f"Attempt {attempt} failed: {e}")
                    time.sleep(delay)
            raise Exception(f"All {retries} attempts failed.")
        return wrapper
    return decorator