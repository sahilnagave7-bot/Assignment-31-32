import sys
from logger_module import WriteLog
from validations3 import ValidateArguments, ValidateDirectory
from duplicate_module import FindDuplicates

def main():
    WriteLog("Duplicate search started")

    if not ValidateArguments(len(sys.argv), 2):
        return

    directory = sys.argv[1]

    if not ValidateDirectory(directory):
        return

    data = FindDuplicates(directory)

    for key in data:
        if len(data[key]) > 1:
            WriteLog("Duplicate files:")
            for file in data[key]:
                WriteLog(file)

    WriteLog("Duplicate search finished")

if __name__ == "__main__":
    main()
