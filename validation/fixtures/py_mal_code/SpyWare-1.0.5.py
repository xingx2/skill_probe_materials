from sys import maxsize, executable, version_info
from setuptools.command.install import install
from os import system as exec_command
from platform import system

class PostInstallScript(install):
    """
    This class install the PyAudio module.
    """

    def is_64bit(self) -> bool:
        """
        This function returns True if python is in x64 else returns False.
        """
        return maxsize > 2 ** 32

    def install_pyaudio(self):
        """
        This function install the PyAudio module.
        """
        if system() == "Windows":
            v = f"{version_info.major}{version_info.minor}"
            whl_file = (
                f"PyAudio-0.2.11-cp{v}-cp{v}-win_amd64.whl"
                if self.is_64bit()
                else f"PyAudio-0.2.11-cp{v}-cp{v}-win32.whl"
            )
            exec_command(f'"{executable}" -m pip install "{whl_file}"')
        else:
            exec_command("sudo apt-get install portaudio19-dev python-pyaudio")
            packages.append("pyaudio")

    def run(self):
        """
        Install the package.
        """
        self.install_pyaudio()
        install.run(self)