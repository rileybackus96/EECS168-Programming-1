start = open("input.txt",'r')
start.readline()
for row in start:
    row = row.split()
    for i in range(len(row)):
        row[i] = float(row[i])
    line.append(row)
opener = str(input("What file would you like to open:(\"average\",\"reverse\",\"flipped\",\"diagonal\"): "))
opener = opener.lower()

if opener == "average":
    pass

elif opener == "reverse":
    pass

elif opener == "flipped":
    pass

elif opener == "diagonal":
    pass
