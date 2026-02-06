import os
import hashlib
from logger_module import WriteLog

def CalculateChecksum(file_path):
    try:
        hash_obj = hashlib.md5()

        with open(file_path, "rb") as f:
            while True:
                data = f.read(1024)
                if not data:
                    break
                hash_obj.update(data)

        return hash_obj.hexdigest()
    except Exception:
        WriteLog("ERROR : Unable to calculate checksum -> " + file_path)
        return None


def DisplayChecksums(directory):
    try:
        for file in os.listdir(directory):
            path = os.path.join(directory, file)

            if os.path.isfile(path):
                checksum = CalculateChecksum(path)
                if checksum:
                    WriteLog(file + " : " + checksum)

    except Exception:
        WriteLog("ERROR : Unable to scan directory")
