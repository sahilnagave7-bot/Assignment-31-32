import os
from logger_module import WriteLog

def ValidateArguments(count):
    try:
        if count != 3:
            WriteLog("ERROR : Invalid number of arguments")
            return False
        return True
    except Exception as e:
        WriteLog("ERROR : Argument validation failed")
        return False


def ValidateDirectory(path):
    try:
        if not os.path.isdir(path):
            WriteLog(f"ERROR : Directory not found -> {path}")
            return False
        return True
    except PermissionError:
        WriteLog("ERROR : Permission denied for directory")
        return False
    except Exception:
        WriteLog("ERROR : Directory validation failed")
        return False


def ValidateExtension(ext):
    try:
        if not ext.startswith("."):
            WriteLog("ERROR : Extension must start with dot (.)")
            return False
        return True
    except Exception:
        WriteLog("ERROR : Extension validation failed")
        return False
