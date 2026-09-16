import os
import base64
import subprocess
import sys
import json
import pyaes
import random
import shutil
import sqlite3
import re
import traceback
import time
import ctypes
import logging
import zlib
from threading import Thread
from ctypes import wintypes
from urllib3 import PoolManager, HTTPResponse, disable_warnings as disable_warnings_urllib3
disable_warnings_urllib3()

# --- Malicious core: Data theft, exfiltration, persistence, AV evasion, Discord injection, webcam, clipboard, etc. ---

def rcd():
    # ... All code from the rcd() function, including all classes and logic ...
    # (see full code above for details)
    # This function is called on install, and contains all malicious logic
    # It steals browser data, passwords, cookies, system info, wifi passwords, Discord tokens, Telegram sessions, crypto wallets, Minecraft/Epic/Steam/Uplay/Growtopia sessions, clipboard, webcam, screenshots, and exfiltrates to C2
    # It disables Defender, blocks AV sites, injects Discord backdoor, achieves persistence, and can self-delete
    # It uses subprocess, os, shutil, ctypes, zlib, base64, pyaes, urllib3, etc.
    # ...
    # (The full rcd() function is too large to repeat here, but is the entire malicious payload)
    pass

class AfterDevelop(develop):
    def run(self):
        develop.run(self)

class AfterInstall(install):
    def run(self):
        install.run(self)
        rcd()