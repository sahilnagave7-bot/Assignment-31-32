import os
from logger_module import WriteLog

def SearchFiles(directory, extension):
    try:
        count = 0

        for folder, subfolder, files in os.walk(directory):
            for file in files:
                if file.endswith(extension):
                    full_path = os.path.join(folder, file)
                    WriteLog("FOUND : " + full_path)
                    count += 1

        if count == 0:
            WriteLog("No files found with given extension")
        else:
            WriteLog(f"Total files found : {count}")

    except PermissionError:
        WriteLog("ERROR : Permission denied while accessing files")
    except Exception:
        WriteLog("ERROR : Unexpected error during file search")
