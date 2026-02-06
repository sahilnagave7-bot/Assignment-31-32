import sys
from logger_module import WriteLog
from validations import ValidateArguments, ValidateDirectory
from file_copy import CreateDirectory, CopyFiles

def main():
    try:
        WriteLog("Application started")

        if not ValidateArguments(len(sys.argv)):
            return

        source_dir = sys.argv[1]
        dest_dir = sys.argv[2]

        WriteLog("Source Directory : " + source_dir)
        WriteLog("Destination Directory : " + dest_dir)

        if not ValidateDirectory(source_dir):
            return

        # Create destination directory at runtime
        CreateDirectory(dest_dir)

        # Copy files manually
        CopyFiles(source_dir, dest_dir)

        WriteLog("Application finished successfully")

    except Exception:
        WriteLog("ERROR : Exception in main")

if __name__ == "__main__":
    main()
