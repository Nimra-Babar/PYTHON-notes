import pyttsx3
engine = pyttsx3.init()
engine.say("heYY NIMRA i want to tell you something important thing that   I LOVE YOU")
engine.runAndWait()


import os
#specify the direcotry you want to list
directory_path = r"C:\Users\hp\source\repos\ConsoleApplication6\ConsoleApplication6"

#list all the files in the directory
content=os.listdir(directory_path)
#print each file and directoryy name
for item in content:
    print(item)
    