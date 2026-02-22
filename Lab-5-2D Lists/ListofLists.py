#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
'''
Author: Riley Backus
KUID: 3139390
Date: 10/2/23
Lab: lab#5
Last modified: 10/8/23
Purpose: Manipulate Lists of Lists
'''
linenumber = 0
dinumber = 0
colnumber = -1
line = []
col = []
start = open("input.txt",'r')
start.readline()
#for row in start:
#    row = row.split()
#    for i in range(len(row)):
#        row[i] = float(row[i])
#    line.append(row)
opener = str(input("What file would you like to open:(\"average\",\"reverse\",\"flipped\",\"diagonal\",\"transpose\"): "))
opener = opener.lower()

if opener == "average":
    end = open("average.txt","w")
    for row in start:
        stripped = row.strip()
        line.append(stripped)
        linenumber += 1
        for num in line:
            digit = num.split()
            for i in range(len(digit)):
                digit[i] = float(digit[i])
        end.write('The average of line '+str(linenumber)+' is: '+str(sum(digit)/len(digit))+"\n")
    end.close()
elif opener == "reverse":
    end = open("reverse.txt","w")
    for row in start:
        stripped = row.strip()
        line.append(stripped)
        for num in line:
            digit = num.split()
            digit = digit[::-1]
            col.append(digit)
            colnumber += 1
        end.write(str(col[colnumber]) + "\n")
    end.close()
elif opener == "flipped":
    end = open("flipped.txt","w")
    for row in start:
        stripped = row.split()
        line.append(stripped)
    for row in reversed(line):
        end.write(str(row)+ "\n")
    end.close()
elif opener == "diagonal":
    end = open("diagonal.txt","w")
    for row in start:
        stripped = row.strip()
        stripped = stripped
        line.append(stripped)
        for num in line:
            digit = num.split()
        col.append(digit)
    for c in range(len(col[0])):
        for r in range(len(col)):
            end.write(f'{col[r][c]}, ')
        end.write("\n")
elif opener == "transpose":
    end = open("transpose.txt","w")
    for row in start:
        stripped = row.strip()
        stripped = stripped
        line.append(stripped)
        for num in line:
            digit = num.split()
        col.append(digit)
    for c in range(len(col[0])):
        for r in range(len(col)):
            end.write(f'{col[r][c]}, ')
        end.write("\n")
else:
    print('Invalid option')
end.close()
#ik there is a lot of extra lines in this code but i ran outa time to pretty it up :(
