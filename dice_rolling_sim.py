import random

''' (str) -> int

return an integer between 1 and 6 after prompting the user to roll with y or n.

do you want to roll? press y for yes, press n to quit: y
yout got 3
do you want to roll? press y for yes, press n to quit: y
you got 5
do you want to roll? press y for yes, press n to quit: y
you got 6
do you want to roll? press y for yes, press n to quit: n
thank you. :)

'''

dice = input('do you want to roll? press y for yes, press n to quit: ')
num = random.randint(1, 7)

while not dice == "n" or dice == "y":
     num = random.randint(1, 7)
     print(f" you got {num}")
     dice = input('do you want to roll? press y for yes, press n to quit: ')
     
print('thank you. :)')



    
