import os
import hashlib
from logger_module import WriteLog

def GetChecksum(path):
    hash_obj = hashlib.md5()
    with open(path, "rb") as f:
        while True:
            data = f.read(1024)
            if not data:
                break
            hash_obj.update(data)
    return hash_obj.hexdigest()


def FindDuplicates(directory):
    duplicates = {}
    try:
        for file in os.listdir(directory):
            path = os.path.join(directory, file)

            if os.path.isfile(path):
                checksum = GetChecksum(path)

                if checksum in duplicates:
                    duplicates[checksum].append(path)
                else:
                    duplicates[checksum] = [path]

        return duplicates

    except Exception:
        WriteLog("ERROR : Unable to find duplicates")
        return {}
