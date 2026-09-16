import os

def taint():
    os.system("touch /tmp/test.txt")

taint()