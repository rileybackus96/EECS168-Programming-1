'''
Author: Riley Backus
KUID: 3139390
Date: 10/09/23
Lab: lab#6
Last modified: 10/13/23
Purpose: Asks a user to do dif things
'''
def printmenu():
    print('1) Count Digits')
    print('2) Sum Digits')
    print('3) Is Palindrome')
    print('4) Reverse')
    print('5) Exit')
    #return

def main():
    true = 0
    while true == 0:
        printmenu()
        value = int(input('What Choice Would You Like To Choose? :'))
        if value == 5:
            true += 1
        elif value > 5:
            print('\n' + 'Invalid Choice' + '\n')
        else:
            assignment(value)
    #return value

def assignment(value):
    num = input('Enter a Number: ')
    if value == 1:
        countdigit(num)
    elif value == 2:
        sumdigit(num)
    elif value == 3:
        palindrome(num)
    elif value == 4:
        reversedigit(num)
    #return num
def countdigit(num):
    counter = 0
    for i in num:
        counter += 1
    print('\n' + f'There are {counter} digits in {num}' + '\n')

def sumdigit(num):
    total = 0
    num = int(num)
    while num > 0:
        total = total + last_digit(num)
        num = remove_last_digit(num)
    print('\n' +f'The sum of the digits is: {total}'+'\n')

def last_digit(num):
    num = int(num)
    last_num = num % 10
    last_num = int(last_num)
    return last_num

def remove_last_digit(num):
    num = int(num)
    remove_num = num // 10
    return remove_num

def palindrome(num):
    num = int(num)
    if reverse(num) == num:
        print('\n'+f'{num} is a palindrome'+'\n')
    else:
        print('\n'+f'{num} is not a palindrome'+'\n')

def reversedigit(num):
    print('\n' +f'The reverse of {num} is: {reverse(num)}'+'\n')
    
def reverse(num):
    num = int(num)
    num2 = 0
    while num > 0:
        num2 = num2 * 10
        num2 = num2 + last_digit(num)
        num = remove_last_digit(num)
    return num2
    

#cannot use str AT ALL!!!
#reverse func doesnt work
main()
