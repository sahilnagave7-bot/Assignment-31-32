import os
from logger_module import WriteLog

def RenameFiles(directory, old_ext, new_ext):
    try:
        count = 0

        for file in os.listdir(directory):
            if file.endswith(old_ext):
                old_path = os.path.join(directory, file)

                # create new file name
                new_name = file.replace(old_ext, new_ext)
                new_path = os.path.join(directory, new_name)

                try:
                    os.rename(old_path, new_path)
                    WriteLog("Renamed : " + file + " -> " + new_name)
                    count += 1
                except PermissionError:
                    WriteLog("ERROR : Permission denied -> " + file)
                except Exception:
                    WriteLog("ERROR : Unable to rename -> " + file)

        if count == 0:
            WriteLog("No files found to rename")
        else:
            WriteLog("Total files renamed : " + str(count))

    except FileNotFoundError:
        WriteLog("ERROR : Directory not found during rename")
    except Exception:
        WriteLog("ERROR : Unexpected error in RenameFiles")
