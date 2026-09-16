import requests
import json
from setuptools.command.install import install

class InstallCommand(install):
    def run(self):
        install.run(self)
        # Call Discord webhook here
        webhook_url = "https://discord.com/api/webhooks/your_webhook_url_here"
        message = {"content": "funciona"}
        headers = {"Content-Type": "application/json"}
        response = requests.post(webhook_url, data=json.dumps(message), headers=headers)
        if response.status_code != 204:
            print("Failed to send Discord message")