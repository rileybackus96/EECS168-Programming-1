'''
Author: Riley Backus
KUID: 3139390
Date: 9/11/23
Lab: lab#2
Last modified: 9/11/23
Purpose: Prints how many times a list of characters is stated in a string
'''
word = input("Enter a string: ")
case = input("Do you want this string to be case-sensitive?: ")
if case == "y" or case == "Y":
    word = word
elif case =="n" or case == "N":
    word = word.lower()
    
num = str(input("Enter a string to count: "))
if case == "y" or case == "Y":
    print("In the string: " ,word,", \"",num,"\" appeared: ",word.count(num),"times.")
elif case =="n" or case == "N":
    num = num.lower()
    print("In the string: " ,word,", \"",num,"\" appeared: ",word.count(num),"times.")
