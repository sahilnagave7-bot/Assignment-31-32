import os
from logger_module import WriteLog

def ValidateArguments(count, expected):
    try:
        if count != expected:
            WriteLog("ERROR : Invalid number of arguments")
            return False
        return True
    except Exception:
        WriteLog("ERROR : Argument validation failed")
        return False


def ValidateDirectory(path):
    try:
        if not os.path.isdir(path):
            WriteLog("ERROR : Directory not found -> " + path)
            return False
        return True
    except Exception:
        WriteLog("ERROR : Directory validation failed")
        return False
