import sys
from logger_module import WriteLog
from validations3 import ValidateArguments, ValidateDirectory
from checksum_module import DisplayChecksums

def main():
    WriteLog("Checksum script started")

    if not ValidateArguments(len(sys.argv), 2):
        return

    directory = sys.argv[1]

    if not ValidateDirectory(directory):
        return

    DisplayChecksums(directory)

    WriteLog("Checksum script finished")

if __name__ == "__main__":
    main()
