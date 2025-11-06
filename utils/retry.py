import time
import logging

def retry(max_attempts=3, delay=2):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    logging.warning(f"Attempt {attempt} failed: {e}")
                    time.sleep(delay)
            raise Exception(f"All {max_attempts} attempts failed.")
        return wrapper
    return decorator