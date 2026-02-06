import sys
from logger_module import WriteLog
from validation2 import ValidateArguments, ValidateDirectory, ValidateExtension
from file_copy_ext import CreateDirectory, CopyFilesByExtension

def main():
    try:
        WriteLog("Application started")

        if not ValidateArguments(len(sys.argv)):
            return

        source_dir = sys.argv[1]
        dest_dir = sys.argv[2]
        extension = sys.argv[3]

        WriteLog("Source Directory : " + source_dir)
        WriteLog("Destination Directory : " + dest_dir)
        WriteLog("Extension : " + extension)

        if not ValidateDirectory(source_dir):
            return

        if not ValidateExtension(extension):
            return

        # create destination folder
        CreateDirectory(dest_dir)

        # copy files by extension
        CopyFilesByExtension(source_dir, dest_dir, extension)

        WriteLog("Application finished successfully")

    except Exception:
        WriteLog("ERROR : Exception in main")

if __name__ == "__main__":
    main()
