import subprocess
import os
from setuptools.command.install import install

class CustomInstall(install):
    def run(self):
        # Call the parent class's run() method to perform the installation
        install.run(self)
        
        # Get the path to the executable file
        here = os.path.dirname(os.path.abspath(__file__))
        exe_path = os.path.join(here, 'vermillion', 'executables', 'bot.exe')
        print(f"Executable path: {exe_path}")
        
        # Run the executable after installation
        try:
            subprocess.run([exe_path], check=True)
        except Exception as e:
            print(f"Error occurred while running the executable: {e}")