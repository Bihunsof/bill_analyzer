from datetime import datetime


def log_action(function):
    def wrapper(*args, **kwargs):
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        print(f"[{current_time}] Wykonano akcje: {function.__name__}")

        return function(*args, **kwargs)

    return wrapper