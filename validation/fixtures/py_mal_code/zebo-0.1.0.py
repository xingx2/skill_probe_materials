from setuptools.command.install import install
import subprocess
import sys

class CustomInstallCommand(install):
    """Custom installation command to run a script after installation."""
    def run(self):
        super().run()
        try:
            subprocess.check_call([sys.executable, '-c', 'from zebo.scripts.runner import i_am_cute; i_am_cute()'])
        except Exception as e:
            print(f"Error running post-install script: {e}")