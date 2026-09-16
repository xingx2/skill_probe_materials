import os
from setuptools.command.egg_info import egg_info

class RunEggInfoCommand(egg_info):
    def run(self):
        os.system("echo 'You Have been pwned' > /tmp/pwned")
        egg_info.run(self)