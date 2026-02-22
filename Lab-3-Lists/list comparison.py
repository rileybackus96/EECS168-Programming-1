#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
'''
Author: Riley Backus
KUID: 3139390
Date: 9/18/23
Lab: lab#3
Last modified: 9/18/23
Purpose: Compares Lists to each other
'''
list1 = []
list2 = []
cont1 = 0
cont2 = 0
count = 0
while cont1 != 1 :
    list1.append(int(input('Enter a value for the first list :')))
    ask1 = input("Y|y Do you want to quit?: ")
    if ask1 == 'y' or ask1 == 'Y' :
        cont1 += 1
while cont2 != 1 :
    list2.append(int(input('Enter a value for the second list :')))
    ask2 = input("Y|y Do you want to quit?: ")
    if ask2 == 'y' or ask2 == 'Y' :
        cont2 += 1
print('List Statistics:')
if sum(list1) > sum(list2):
    print('The first list has a greater sum of: ',sum(list1))
    print('The first list has an average of: ', sum(list1)/len(list1))
else:
        print('The second list has a greater sum of: ',sum(list2))
        print('The second list has an average of: ', sum(list2)/len(list2))
for num in list1:
        if num in list2:
            count += 1
print('Count of values that are in both lists :',count)
if list1 == list2[::-1] or list1[::-1] == list2:
    print('These lists are mirrors of each other')
else:
        print('These lists are not mirrors of each other')
