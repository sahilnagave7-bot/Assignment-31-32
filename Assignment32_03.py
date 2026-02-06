import sys
import os
from logger_module import WriteLog
from validations3 import ValidateArguments, ValidateDirectory
from duplicate_module import FindDuplicates

def main():
    WriteLog("Duplicate removal started")

    if not ValidateArguments(len(sys.argv), 2):
        return

    directory = sys.argv[1]

    if not ValidateDirectory(directory):
        return

    data = FindDuplicates(directory)

    for key in data:
        if len(data[key]) > 1:
            files = data[key]
            original = files[0]

            for duplicate in files[1:]:
                try:
                    os.remove(duplicate)
                    WriteLog("Deleted duplicate : " + duplicate)
                except Exception:
                    WriteLog("ERROR : Unable to delete -> " + duplicate)

    WriteLog("Duplicate removal finished")

if __name__ == "__main__":
    main()
