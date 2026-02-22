'''
... Author: Riley Backus
... KUID: 3139030
... Date: 9/11/23
... Lab: lab#2
... Last modified: 9/15/23
... Purpose: Word guessing game
... '''
'\nAuthor: Riley Backus\nKUID: 3139030\nDate: 9/11/23\nLab: lab#2\nLast modified: 9//23\nPurpose: Word guessing game\n'
phrase = "bringcoffee"
tries = 1
count = 0
guess = str(input("Guess the secret word: "))
guess = guess.lower()
while guess != phrase:
    for char in guess:
        if char in phrase:
            count += 1
    if count <= 0:
        print("To Few Characters")
    elif count > 0 and count < len(phrase):
        print ("You got",count, "letters correct")
    elif count + 1 > len(phrase):
        print ("Too Many Characters")
    count = 0
    guess = str(input("Guess the secret word: "))
    tries += 1
else:
    print("Congratulations!! It took:",tries,"tries.")
