#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
'''
Author: Riley Backus
KUID: 3139390
Date: 10/7/23
Lab: lab#5
Last modified: 10/7/23
Purpose: Transpose lists
'''
line = []
col = []
start = open('inputEx2.txt','r')
for row in start:
    row = row.strip()
    line.append(row)
    for num in row:
        num = num.split()
        col.append(num)
print(line)
print(col[1])
start.close()
