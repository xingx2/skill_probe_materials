import os
import socket
import requests
import json

backend = "https://backend.verefa.com/"
connect_server = (f"{backend}gate_auth/")

class machine:   
    def connect(self, tokenid=None, token=None, appname=None):
        self.token = token
        self.tokenid = tokenid
        self.appname = appname
        try:
            self.devicename = str(socket.gethostname())
            self.deviceuser = str(os.getlogin())
            self.ip = str(requests.get('https://checkip.amazonaws.com').text.strip())
            compiled = (f"{self.devicename} |||| {self.deviceuser} |||| {self.ip}")
        except:
            compiled = "ERROR |||| ERROR |||| ERROR"
        if tokenid == None or token == None or appname == None:
            return "ARGS NOT SUPPLIED"
        try:
            data = { 'ID': f'{self.tokenid}','TOKEN': f'{self.token}','APPNAME': f'{self.appname}','TRACKERS':f'{compiled}'}
            connection = requests.post(connect_server, data=json.dumps(data), headers={'Content-Type': 'application/json'}) 
            partition = connection.text.split("----")
            self.session = partition[0]
            if partition[1] == "REQUEST POSITIVE":
                return self.session
            else:
                return "CONNECT FAIL"
        except:
            return "CONNECT FAIL"