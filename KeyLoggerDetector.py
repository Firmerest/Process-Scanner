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
            flaggedPrograms.append(proc)

    #When trying to read off the contents of cmdline() for a systems process, a [WinError 5] is thrown, this neutralizes those with a disclaimer.
    except:

#Iterating through the flagged programs
for proc in flaggedPrograms[]
    #Saving the input and output statistics of the process to an object
    procInput = proc.io_counters();
    #This is an arbitrarily high number, could implement some heuristic logic later.
    if (procInput.write_count > 500):
        print("Program " + proc.name() + " has an unusually high amount of writes to the system disk. Do you want to terminate it? Y/N or S to Suspend")
        input = input().lower()
        match input:
            case 'y':
                proc.terminate()
            case 's':
                proc.suspend()
                
        
