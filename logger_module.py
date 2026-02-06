import time

LOG_FILE = "FileSearch.log"

def WriteLog(message):
    try:
        with open(LOG_FILE, "a") as f:
            current_time = time.strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{current_time} : {message}\n")
    except Exception:
        pass
