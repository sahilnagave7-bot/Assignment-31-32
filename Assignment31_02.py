import sys
from logger_module import WriteLog
from validation2 import ValidateArguments, ValidateDirectory, ValidateExtension
from file_rename import RenameFiles

def main():
    try:
        WriteLog("Application started")

        if not ValidateArguments(len(sys.argv)):
            return

        directory = sys.argv[1]
        old_ext = sys.argv[2]
        new_ext = sys.argv[3]

        WriteLog("Directory : " + directory)
        WriteLog("Old Extension : " + old_ext)
        WriteLog("New Extension : " + new_ext)

        if not ValidateDirectory(directory):
            return

        if not ValidateExtension(old_ext):
            return

        if not ValidateExtension(new_ext):
            return

        RenameFiles(directory, old_ext, new_ext)

        WriteLog("Application finished successfully")

    except Exception:
        WriteLog("ERROR : Exception in main")

if __name__ == "__main__":
    main()
