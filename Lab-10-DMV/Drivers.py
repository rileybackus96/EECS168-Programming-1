'''
Author: Riley Backus
KUID: 3139390
Date: 11/15/23
Lab: lab#10
Last modified: 11/26/23
Purpose: Classifies Drivers based on spreadsheet data
'''
from dmv import DMV

def main():
    true = 0
    while true == 0:
        try:
            question = str(input("Enter the file name you would like to open: "))
            List_of_drivers = open(f'{question.capitalize()}'+'.csv','r')
            DMV()
            true += 1
        except:
            print("Invalid file name")   

if __name__ == "__main__":
   main()
