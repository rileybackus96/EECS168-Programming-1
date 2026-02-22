#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
'''
Author: Riley Backus
KUID: 3139390
Date: 9/25/23
Lab: lab#4
Last modified: 9/25/23
Purpose: Records the websites you visited
'''
current = 0
inputfile = open("inputfile.txt", "r")
webhistory = open("webhistory.txt","w")
history = []
for line in inputfile:
    linesplit = line.split()
    if linesplit[0] == "HISTORY":
        webhistory.write('Oldest' + "\n"+ "\n" + "========"+"\n"+ "\n")
        for i in range(len(history)):
            if i == current - 1:
                webhistory.write(history[i] + "<====="+"\n"+ "\n")
            else:
                webhistory.write(history[i]+"\n"+ "\n")
        webhistory.write('=========' + "\n"+ "\n" + "Newest"+"\n"+ "\n"+ "\n")
    elif linesplit[0] == "NAVIGATE":
        while len(history) > current:
           history.pop() 
        history.append(linesplit[1])
        current += 1
    elif linesplit[0] == "BACK":
        if current > 0 :
            current += -1
    elif linesplit[0] == "FORWARD":
        if current < (len(history) -1) :
            current += 1
    elif linesplit[0] == "EXIT":
        inputfile.close()
        webhistory.close()
        break

