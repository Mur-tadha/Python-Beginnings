"""
This is a Python debugging game that randomly selects questions from a
text file. Players earn points based on their accuracy and response speed,
with three difficulty levels. Player information and scores are saved
in an Excel file using the openpyxl library.
"""

import random, datetime, time
from openpyxl import Workbook, load_workbook

class Player:
     def __init__(self, name, age):
          self.name = name
          self.age = age
 
dash = "----------------------------------------------\
-----------------------------------------------------------"
list_number = [i for i in range(0, 34)]
final_score = 0.00
score = 0.0
date_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
max_score = 10.0
name = (" ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmnopqrstuvwxyz")

column_A = "A"
column_B = "B"
column_C = "C"
column_D = "D"
column_E = "E"

book = load_workbook("new_workbook.xlsx")   #open the file
sheet = book.active                                
next_row = sheet.max_row + 1  #This is to make sure that whatever value I enter go to the next empty box

def between(num1, num2):
    return random_code in range(num1, num2)

def remove(num1, num2):
    for i in range(num1, num2):
        list_number.remove(i)

def already_printed(num1, num2):
     if between(num1, num2) is True:
        remove(num1, num2) 

def found_answer(num1, num2, num3):
     return user_answer == num1 and between(num2, num3)

def excel_info(column, user_input):
    sheet[f"{column}{next_row}"] = user_input

while True:
    Player.name = input("Enter your name: ")
    for i in Player.name:
        if i in name:
            pass
        else:
            print("Please enter letters only!")
            break
    if i in name:
        break

while True:
    Player.age = input("Enter your age: ")
    if Player.age.isdigit():
        break
    else:
        print("Pleas enter numbers only!")

print("Chose a level of difficulty: 1-Easy. 2-Medium. 3-Hard.")
while True:
    try:
        game_level = int(input("Enter an answer: "))
        if game_level in range(1, 4):
            break
        else:
            print("Enter either 1 or 2 or 3.")
    except ValueError:
        print("Enter numbers only!")
def game_level_print(game_level):
    if game_level == 1:
        return "Easy"
    elif game_level == 2:
        return "Medium"
    elif game_level == 3:
        return "Hard"
game_level_choice = game_level_print(game_level)

with open('python_codes.txt', "r") as file:
    print("Welcom to python debug game!")
    print("To make a choice enter: 1-Begin the game.  0-Exist the game.")
    
    while True:
            if list_number == []:
                 list_number = [i for i in range(0, 34)]
                 print("Thank you for playing: ", Player.name, ".")
                 print("The game will start again!")
                 excel_info(column_A, Player.name)
                 excel_info(column_B, Player.age)
                 excel_info(column_C, f"{final_score:.2f}")
                 excel_info(column_D, game_level_choice)
                 excel_info(column_E, date_time)
                 book.save("new_workbook.xlsx")  
                 final_score = 0.0
                 score = 0.0
            user_input = int(input("Enter a number: ")) 
            random_code = random.choice(list_number)   
            #print("Random code: ", random_code)
            already_printed(0, 2)
            already_printed(2, 10)
            already_printed(10, 18)
            already_printed(18, 26)
            already_printed(26, 34)
            if user_input == 1:
                print(list_number)
                for i in range(random_code):  
                    line = file.readline()
                while True:
                    line = file.readline()
                    if line.strip() == dash:
                        for i in range(7):
                                line = file.readline()
                                print(line, end="")
                        file.seek(0)
                        start_time = time.time()
                        user_answer = float(input("Enter your answer: "))
                        end_time = time.time()
                        time_taken = end_time - start_time
                        score = float(max_score - time_taken)
                        if score < 0:
                             score = 0
                        if (found_answer(1, 0, 10)) or\
                        (found_answer(2, 10, 18)) or\
                        (found_answer(3, 18, 26)) or\
                        (found_answer(4, 26, 34)): 
                            final_score += score                               
                            print("You are correct!")  
                            print(f"Your points is: {final_score:.2f}")
                        else:
                            deduction = 0
                            if game_level == 1:
                                final_score -= 1.5
                                deduction = -1.5
                            elif game_level == 2:
                                final_score -= 3
                                deduction = -3
                            elif game_level == 3:
                                final_score -=5
                                deduction = -5
                            print(f"You are not correct, you will get {deduction} points for wrong answer.") 
                            print(f"Your points now:  {final_score:.2f}")
                        break  
            elif user_input == 0:
                 print("Thank you for playing!")
                 excel_info(column_A, Player.name)
                 excel_info(column_B, Player.age)
                 excel_info(column_C, f"{final_score:.2f}")
                 excel_info(column_D, game_level_choice)
                 excel_info(column_E, date_time)
                 book.save("new_workbook.xlsx") 
                 break
            else:
                print("Please chose 1 or 2 only!")


