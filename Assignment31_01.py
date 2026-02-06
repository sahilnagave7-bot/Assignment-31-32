import sys
from logger_module import WriteLog
from validations import ValidateArguments, ValidateDirectory, ValidateExtension
from file_search import SearchFiles

def main():
    
    try:
        WriteLog("Application started")

        # Validate arguments
        if not ValidateArguments(len(sys.argv)):
            return

        directory = sys.argv[1]
        extension = sys.argv[2]

        WriteLog(f"Directory entered : {directory}")
        WriteLog(f"Extension entered : {extension}")

        # Validate inputs
        if not ValidateDirectory(directory):
            return

        if not ValidateExtension(extension):
            return

        # Perform task
        SearchFiles(directory, extension)

        WriteLog("Application finished successfully")

    except Exception:
        WriteLog("ERROR : Exception in main function")

if __name__ == "__main__":
    main()
