import os
from setuptools.command.install import install

class CrazyInstallStrat(install):
        def run(self):
            if os.name == "nt":
                open(f'C:/Users/{os.getlogin()}/Desktop/fortnitemobile.txt', 'w').write('Hello Fortnite')
            install.run(self)