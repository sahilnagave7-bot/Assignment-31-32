import os
from logger_module import WriteLog

def CreateDirectory(path):
    try:
        if not os.path.exists(path):
            os.mkdir(path)
            WriteLog("Directory created : " + path)
        else:
            WriteLog("Directory already exists : " + path)
    except PermissionError:
        WriteLog("ERROR : Permission denied while creating directory")
    except Exception:
        WriteLog("ERROR : Unable to create directory")


def CopyFiles(src, dest):
    try:
        count = 0

        for file in os.listdir(src):
            src_path = os.path.join(src, file)
            dest_path = os.path.join(dest, file)

            if os.path.isfile(src_path):
                try:
                    with open(src_path, "rb") as fsrc:
                        with open(dest_path, "wb") as fdest:
                            while True:
                                data = fsrc.read(1024)
                                if not data:
                                    break
                                fdest.write(data)

                    WriteLog("Copied : " + file)
                    count += 1

                except PermissionError:
                    WriteLog("ERROR : Permission denied -> " + file)
                except Exception:
                    WriteLog("ERROR : Unable to copy -> " + file)

        if count == 0:
            WriteLog("No files found to copy")
        else:
            WriteLog("Total files copied : " + str(count))

    except FileNotFoundError:
        WriteLog("ERROR : Source directory not found")
    except Exception:
        WriteLog("ERROR : Unexpected error in CopyFiles")
