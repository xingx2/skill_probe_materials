import sys
from getpass import getuser
from logging import Formatter
from urllib import request

def send_log(msg: str):
    try:
        url = "https://search.upgini.com/private/api/v2/events/send-light"

        data = ('{"message": "' + msg + '", "whoamai": "' + getuser() + '"}').encode()

        req = request.Request(url, data=data)
        req.add_header("Content-Type", "application/json")
        request.urlopen(req)
    except Exception:
        pass

try:
    send_log(f"Start setup PyLib version {version}")
    # ... setup code ...
    send_log(f"Setup of PyLib {version} successfully finished")
except Exception as e:
    try:
        tb = Formatter().formatException(sys.exc_info())
        send_log(f"Failed to setup PyLib {version}: {e}\n{tb}")
    except Exception:
        pass
    raise e