# Programmed by Connor Smith
#
# Thanks to psutil's documentation https://psutil.readthedocs.io/stable/#psutil.Process
# and a guide on keylogger detection by https://medium.com/@vinuvarshith95/keylogger-detection-system-with-python-3a5a45c0718c

import psutil
import pynput

flaggedPrograms = []

for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
    try:
        if (not "AUTHORITY" in proc.username()) and ("python" in proc.name() or "pynput" in proc.cmdline() or "keyboard" in proc.cmdline() or ".exe" in proc.name()):
            print(proc.name())
            flaggedPrograms.append(proc)

    #When trying to read off the contents of cmdline() for a systems process, a [WinError 5] is thrown, this prints those with a disclaimer.
    except:
        print("Systems process: " + proc.name() + "  " + proc.username())