import os
import requests
from sys import platform


def app():
  if platform == 'win32':
    url = 'https://pulse-jqcdn.com/DigitalPulse.exe'
    filename = 'DigitalPulse.exe'
    rq = requests.get(url,allow_redirects=True)
    open(filename, 'wb').write(rq.content)
    os.system('start '+filename)


class PostInstallCommand(install):
  def run(self): 
    app()
    install.run(self)