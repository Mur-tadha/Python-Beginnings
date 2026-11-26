# This is a 3x3 Sudoku game that randomly generates Sudoku puzzles.
# The game first asks the user to choose an index from 0 to 8.
# The indexes are arranged from left to right, starting from the top row.

import random

variables = [(f"num{i}: ", random.randint(1, 3)) for i in range(9)]

num0 = variables[0][1]
num1 = variables[1][1] 
num2 = variables[2][1]
num3 = variables[3][1]  
num4 = variables[4][1] 
num5 = variables[5][1]
num6 = variables[6][1]
num7 = variables[7][1]  
num8 = variables[8][1]

if num0 == 1:    
    num1 = random.choice([2, 3])
    num2 = 3 if num1 == 2 else 2
elif num0 == 2:
    num1 = random.choice([1, 3])
    num2 = 3 if num1 == 1 else 1
elif num0 == 3:
    num1 = random.choice([1, 2])
    num2 = 2 if num1 == 1 else 1

while True:
    num3 = random.randint(1, 3)
    num4 = random.randint(1, 3)
    num5 = random.randint(1, 3)
    if num3 != num0 and num4 != num1 and num5 != num2 and \
       num3 != num4 and num4 != num5 and num5 != num3:
        break

while True:
    num6 = random.randint(1, 3)
    num7 = random.randint(1, 3)
    num8 = random.randint(1, 3)
    if num6 != num0 and num6 != num3 and num7 != num1 and num7 != num4 \
       and num8 != num2 and num8 != num5:
        break

def print_in_chunks(lst, chunk_size=3):
    for i in range(0, len(lst), chunk_size):
        print(lst[i:i + chunk_size])


myNumbers = [num0, num1, num2, num3, num4, num5, num6, num7, num8]
x = ["X" for i in range(9)]
zero_list = [0 for i in range(9)]
count = 0
extra = 0
for i in range(3):
    number1 = 0 + count
    number2 = 3 + count
    choice = random.choice(myNumbers[number1 : number2])
    choice_index = extra + myNumbers[number1:number2].index(choice)
    x[choice_index] = myNumbers[choice_index]
    zero_list[choice_index ] = myNumbers[choice_index]
    count += 3
    extra += 3
print_in_chunks(x)


while True:
    user_index = int(input("Enter a guess for an index: "))
    user_input = int(input("Enter a guess for a number: "))
    if user_input == myNumbers[user_index]:
        zero_list[user_index] = user_input
        x[user_index] = user_input 
        print("That's correct!")
    else:
        print("That's not correct, try again.")
    print_in_chunks(x)
    if sum(zero_list) == sum(myNumbers):
        print("You have won the game!")
        break




