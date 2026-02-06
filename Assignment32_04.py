import sys
import time
import os
from logger_module import WriteLog
from validations3 import ValidateArguments, ValidateDirectory
from duplicate_module import FindDuplicates

def main():
    start = time.time()
    WriteLog("Duplicate removal with time started")

    if not ValidateArguments(len(sys.argv), 2):
        return

    directory = sys.argv[1]

    if not ValidateDirectory(directory):
        return

    data = FindDuplicates(directory)

    for key in data:
        if len(data[key]) > 1:
            for duplicate in data[key][1:]:
                try:
                    os.remove(duplicate)
                    WriteLog("Deleted duplicate : " + duplicate)
                except Exception:
                    WriteLog("ERROR : Unable to delete -> " + duplicate)

    end = time.time()
    WriteLog("Execution time : " + str(end - start) + " seconds")
    WriteLog("Script finished")

if __name__ == "__main__":
    main()
