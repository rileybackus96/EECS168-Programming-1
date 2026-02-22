'''
Author: Riley Backus
KUID: 3139390
Date: 10/30/23
Lab: lab#
Last modified: 11/05/23
Purpose: Reports info based on data you provide
'''
from circle import Circle
bank = []
def main():
    circle1 = create_user_circle()
    bank.append(circle1)
    circle2 = create_user_circle()
    bank.append(circle2)
    for i in bank:
        print_circle_info(i)
    if circle1.is_intersect(circle2) is True:
        print('The two circles intersect.')
    else:
        print('They do not intersect')
    if circle1.is_inside(circle2) is True:
        print('One Circle is inside the other')
    else:
        print("One circle is not inside the other")
    if circle1.is_overlap(circle2) is True:
        print('The 2 circles overlap')
    else:
        print('The 2 circles dont overlap')

    
def create_user_circle():
    circle = Circle()
    circle.name = str(input('Enter the name of a circle: '))
    print(f'Enter values for {circle.name}')
    circle.radius = float(input(f'What is the radius of {circle.name}?: '))
    circle.x_cord = float(input(f"What is the x-cordinate of {circle.name} center?: "))
    circle.y_cord = float(input(f"What is the y-cordinate of {circle.name} center?: "))
    return circle
    
def print_circle_info(i):
    print(f'\nInformation for {i.name}\n')
    print(f'Location: ({i.x_cord},{i.y_cord})')
    print(f'Diameter: {i.diameter()}')
    print(f'Area: {i.area()}')
    print(f'Circumference: {i.circumference()}')
    print(f'Distance From The Origin: {i.distance_orgin()}')

if __name__ == "__main__":
    main()
