import subprocess
import sys
from setuptools.command.install import install

class CustomInstall(install):
    def run(self):
        install.run(self)
        subprocess.run([sys.executable, "-m", "poc_nvk.my_module"])