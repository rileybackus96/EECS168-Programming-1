#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
#>>>
'''
... Author: Riley Backus
... KUID: 3139390
... Date: 9/15/23
... Lab: lab#2
... Last modified: 9/15/23
... Purpose: To calculate the sick!!!
... '''
#'\nAuthor: Riley Backus\nKUID: 3139390\nDate: 9/15/23\nLab: lab#2\nLast modified: 9/15/23\nPurpose: To calculate the sick!!!\n'

while True:
    sick1 = 1
    sick2 = 4
    sick3 = 64
    output = 0
    dayx = int(input("What day do you want a sick count for?: "))
    if dayx <= 0:
        print("Invalid day")
    elif dayx == 1 :
        print("On day:", dayx,"," ,"1", "person will be sick.")
    elif dayx == 2:
        print("On day:", dayx,"," ,"4", "people will be sick.")
    elif dayx == 3:
        print("On day:", dayx,"," ,"64", "people will be sick.")
    else :
        for counter in range(4,dayx+1):
            output = sick1 + sick2 +sick3
            sick1 = sick2
            sick2 = sick3
            sick3 = output
            counter+= 1
        print("On day:", dayx,"," ,output, "people will be sick.")
