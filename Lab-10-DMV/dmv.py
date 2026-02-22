#dmv.py
class DMV:
    def __init__(self):
        from sorting import DriverLisence
        fname = []
        lname = []
        age = []
        vote = []
        lnum = []
        List_of_drivers = open(f'records.csv','r')
        #List_of_drivers = open(f'{question.capitalize()}'+'.csv','r')
        true2 = 0
        for line in List_of_drivers:
            line = line.strip()
            line = line.split(',')
            last_temp = line[0]
            identify = str(last_temp)
            lname.append(last_temp)
            first_temp = line[1]
            fname.append(first_temp)
            age_temp = line[2]
            age.append(age_temp)
            vote_temp = line[3]
            vote.append(vote_temp)
            lnum_temp = line[4]
            lnum.append(lnum_temp)
            identify = DriverLisence()
            identify.last_name = str(last_temp)
            identify.first_name = str(first_temp)
            identify.age = int(age_temp)
            identify.vote = str(vote_temp)
            identify.zip = int(lnum_temp)
            #print(identify.full_info())
        while true2 == 0:
            try:
                print(f'\n ~~~~~~~~~ \n')
                print(f'Select and option:\n1) Print all Drivers Info, sorted by age\n2) Print all 18-20 year old, unregistered voters\n3) Print drivers by first and last initial\n4) Print drivers of a specific age range\n5) Quit')
                print(f'\n ~~~~~~~~~ \n')
                choice = int(input('Enter your choice: '))
            
                if choice == 1:
                    printed = 0
                    age_counter = 0
                    counter = -1
                    while printed < len(age) and age_counter < 76:
                        for i in range(len(age)):
                            if int(age[i]) == age_counter:
                                print(f'{lnum[i]}: {lname[i]}, {fname[i]} ({age[i]}) {vote[i]}')
                                printed += 1
                        age_counter += 1
                        
                if choice == 2:
                    counter = -1
                    for i in age:
                        i = int(i)
                        counter += 1
                        #if i == 18 or i == 19 or i == 20:
                        if i >=18 and i <=20 and vote[counter] == 'N':
                            print(f'{lnum[counter]}: {lname[counter]}, {fname[counter]} ({age[counter]}) {vote[counter]}')

                if choice == 3:
                    question1 = str(input('What letter do you want the last name to start with?: '))
                    question1 = question1.upper()
                    question2 = str(input('What letter do you want the first name to start with?: '))
                    question2 = question2.upper()
                    printed = 0
                    counter = -1
                    count = 0
                    while printed < len(age):
                        check1 = 0
                        check2 = 0
                        printed += 1
                        counter += 1
                        for lastname in lname[counter]:
                            for letter in lastname:
                                if question1 == letter:
                                    check1 += 1
                                else:
                                    pass
                        for firstname in fname[counter]:
                            for letter2 in firstname:
                                if question2 == str(letter2):
                                    check2 += 1
                                else:
                                    pass
                        if check1 == 1 and check2 == 1:
                            print(f'{lnum[counter]}: {lname[counter]}, {fname[counter]} ({age[counter]}) {vote[counter]}')
                            count += 1
                    if count == 0:
                        print('No Records Found')
                if choice == 4:
                    printed = 0
                    counter = -1
                    question1 = int(input('Enter a minimum age you want to view drivers of: '))
                    question2 = int(input('Enter a maximum age you want to view drivers of: '))
                    for i in age:
                        i = int(i)
                        counter += 1
                        if i in range(question1,question2+1):
                            print(f'{lnum[counter]}: {lname[counter]}, {fname[counter]} ({age[counter]}) {vote[counter]}')
                            printed += 1
                    if printed == 0:
                        print('No Results Found')
                    
                if choice == 5:
                    print('Bye Bye')
                    true2 += 1
                
                if choice > 5 or choice <= 0:
                    print('Invalid choice number')
                
            except:
                print('Invalid Choice Option. Try Again')
        
    def __str__(self):
        self = ''
        return self
