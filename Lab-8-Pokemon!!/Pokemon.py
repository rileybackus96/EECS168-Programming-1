'''
Author: Riley Backus
KUID: 3139390
Date: 10/30/23
Lab: lab#8
Last modified: 11/05/23
Purpose: Plays pokemon
'''
import random
poke_dex = {}
US_names = []
JP_names = []
team1 = []
team2 = []
def main():
    true = 0
    dex = open('Dex.txt','r')
    pokemon_dex(dex)
    seperate(poke_dex)
    while true == 0:
        print('++++++++++++++++++')
        print('1) Print Pokedex' + '\n' + '2) Translate' + '\n' + '3) Build A Team' + '\n' + '4) Battle' + '\n' + '5) Exit')
        choice = int(input('\n'+ 'What would you like to do?: '))
        if choice > 5 or choice < 0:
            print('Invalid choice. Try again')
        elif choice == 1:
            print('\n'+'The Pokedex is:'+'\n')
            for x,y in poke_dex.items():
                print(f'{x} : {y}')
            print()
        elif choice == 2:
            translate_dex()
        elif choice == 3:
            building_team()
        elif choice == 4:
            battle()
        elif choice == 5:
            true += 1

def pokemon_dex(dex):
    for line in dex:
        line = line.split()
        english = line[0]
        japenese = line[1]
        build(english,japenese)
    return poke_dex

def build(x,y):       
    poke_dex[x] = y

def seperate(poke_dex):
    for key in poke_dex.keys():
        US_names.append(key)
    for value in poke_dex.values():
        JP_names.append(value)
    return JP_names and US_names

    
def translate_dex():
    looking = str(input('What US pokemon would you like to translate to JP?: '))
    looking = looking.capitalize()
    if looking in poke_dex.keys():
        print('\n' + f'The JP version of {looking} is: {poke_dex[looking]}'+ '\n')
    #elif looking in poke_dex.values():
        #print('hi dad')
    else:
        print('\n' + f'{looking} is not a US pokemon name'+ '\n')

def building_team(name = '',amount=6):
    for i in range(len(team1)):
        team1.pop()
    for i in range(len(team2)):
        team2.pop()
    for num in range(amount):
        first_team = random.choices(US_names)
        team1.append(first_team)
    for num in range(amount):
        second_team = random.choices(US_names)
        team2.append(second_team)
    print(f'Team 1 will be: \n')
    for i in team1:
        print(*i, sep = ", ")
    print(f'\nTeam 2 will be: \n')
    for i in team2:
        print(*i, sep = ", ")
    print()
    return team1
    return team2
    
def battle():
    print('Current teams are: ')
    print(f'Team 1 will be: \n')
    for i in team1:
        print(*i, sep = ", ")
    print(f'\nTeam 2 will be: \n')
    for i in team2:
        print(*i, sep = ", ")
    print()
    wave = 1
    while len(team1) >= 1 and len(team2) >= 1:
        print(f'Wave {wave}')
        print(f'{team1[0]} VS {team2[0]}')
        wave += 1
        if random.randint(1,2) == 1:
            team1.pop(0)
            print(f'{team2[0]} Wins!!\n')
        else:
            team2.pop(0)
            print(f'{team1[0]} Wins!!\n')
    if len(team1) == 0:
        print(f'\nTeam 2 Wins!!!\n')
        print(f'{team2}\n')
    else:
        pass
    if len(team2) == 0:
        print(f'\nTeam 1 Wins!!!\n')
        print(f'Remaining pokemon are: {team1}\n')
    else:
        pass
main()
#print listings without the brackets
