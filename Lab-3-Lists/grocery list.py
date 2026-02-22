#Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
#Type "help", "copyright", "credits" or "license()" for more information.
'''
Author: Riley Backus
KUID: 3139390
Date: 9/18/23
Lab: lab#3
Last modified: 9/21/23
Purpose: Makes a grocery list
'''
grocery=[]
true = 0
while true != 1 :
    print('Welcome to your shopping list!')
    print('1) Add item')
    print('2) Check off item')
    print('3) Print list')
    print('4) Exit')
    choice = int(input("Enter a choice: "))
    if choice == 1 :
        grocery.append(str(input('What would you like to add?: ')))
    if choice == 2 :
        popped = int(input('What would you like to remove?: ')) - 1
        temp = '' # temporary string
        for i in range(len(grocery[popped])):
            if i != 0 and i != len(grocery[popped])-1: # if it's not the first or last letter
                temp += '-' # add - to the string
            else: # if it is the first or last letter
                temp += grocery[popped][i] # add the letter to the string
        grocery[popped] = temp # replace the word with the string we made
    if choice == 3 :
        for i in range(len(grocery)):
            print(i+1, ")", grocery[i])      
    if choice == 4 :
        print("Goodbye!!")
        true += 1

#code needs to dash 2, 3 and 2 needs to be numbered. identify removal to a num
