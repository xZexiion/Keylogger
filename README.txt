Before installing this program, you must check that Python is installed on your machine. To find out, open a command prompt (if you have Windows) or a terminal (if you have MacOS or Linux) and type this:

python --version
If a message such as "Python 3.8.10" appears, it means that Python is correctly installed. If an error message appears, it means that it is not installed yet. You must then go to the official website to download it.

Once Python is installed, you have to perform a final check: you have to see if pip is installed. Generally, pip is pre-installed with Python but we are never sure. Same as for Python, type the following command:

pip --version
If a message such as "pip 20.0.2 from /usr/lib/python3/dist-packages/pip (python 3.8)" appears, you can go ahead and install. The required pynput should install automatically through the requirements.txt.


This keylogger tracks how many times a key or mouse click is pressed numerically rather than sequentially.
i.e.

a - 3
h - 4

NOT

"hello '' my '' name '' is..."

This will also calculate youe overall APM (Actions per minute) over the duration of the session. Take it with a grain of salt, but from testing it seems to be almost 100% accurate.

In you command terminal, navigate to the directory where this program is located and run "python app.py" or "python3 app.py" to execute. Make sure to replace "app.py" with the actual name of the script if you renamed it for convenience.
Alternatively right click the folder from your explorer and press "Open in Terminal" or "Open in Command Prompt" to open the terminal in that directory, then run the command.

Shortcuts such as CTRL+C, V, S, etc will show up as their designated ASCII in the log file, so if you see an odd question mark box, that's what that is. It looks ugly I know, and I tried to add logic to hadle it but the code became too inflated and ugly for my liking, so I opted to leave it as it is.

The program will save your logs intermittently every 10 seconds as a base, this can be edited by changing the value of "save_interval" at the top of the code.
The program will automatically clear the previous data in the log files upon the next instance, so if you want to keep said data please create a safe copy elswhere outside of the folder.
The logs open automatically upon exiting the program for convenience sake. If there is an issue for non Windows OS, I've had no way of testing those, so I can only apologise.
Do not move the log folders out of the folder, or they will not save unless you redirect the pathing yourself.

DO NOT ATTEMPT TO END THE PROGRAM BY PRESSING CTRL+C IN THE TERMINAL, YOUR DATA WILL NOT SAVE AND IT WILL THROW AN ERROR. PLEASE FOLLOW THE INSTRUCTIONS AND TYPE "EXIT".

Note: This script is intended for personal use only and saves data locally. Make sure to use it responsibly and with proper consent. Unauthorized use of keyloggers can be illegal and unethical. Always respect privacy and obtain permission before using such tools.