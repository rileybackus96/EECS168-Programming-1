'''
Author: Riley Backus
KUID: 3139390
Date: 10/23/23
Lab: lab#7
Last modified: 10/2/23
Purpose: Counts repeated words in the Constitution
'''
words = {}
unique = {}
def main():
    intro = 'Welcome To The Word Counter'
    centered = intro.center(55,'=')
    print(centered+'\n')
    ask_file = input("Enter a file name: ")
    input_file = open(f'{ask_file}'+".txt",'r')
    #input_file = open(f'{input("Enter a file name: ")}'+".txt",'r')
    print(f'The file {ask_file} has been processed')
    print(f'Output stored in word_data.txt and unique_words.txt')
    print('Exiting...')
    word_data = open('word_data.txt','w')
    unique_word = open('unique_words.txt','w')
    clean_word(input_file)
    for x,y in words.items():
        word_data.write(f'{x}:{y}\n')
    unique_words(words)
    for x,y in unique.items():
        unique_word.write(f'{x}:{y}\n')

def build_count(word):
    if not(word in words):
        words[word] = 1
    else:
        words[word] = words[word] + 1
    return words
    
def clean_word(input_file):
    for line in input_file:
        line = line.split()
        for word in line:
            word = word.strip(','+';'+'.'+'!'+'?'+':'+'|'+'('+')'+'['+']')
            word = word.lower()
            build_count(word)

def unique_words(words):
    for x,y in words.items():
        if y == 1:
            unique[x] = y
    return unique

main()
#us_constitution
