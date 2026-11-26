# TEACH PYTHON
# These are a few code examples I wrote to learn about different Python topics and libraries.
# Each section is separated by three lines of hashtags.
# Each section contains independent code covering a different topic or library.

import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - \
%(message)s', datefmt='%Y-%m-%d %H:%M')

for i in range(5, 0):
    logging.info(i)

######################################################################################
######################################################################################
######################################################################################
# FOR LOOPS
#Write a code that will print diamond shape using for loops
def print_diamond(n):
    if n % 2 == 0:
        print("Please enter an odd number.")
        return
    # Upper part of the diamond
    for i in range(n // 2):
        print(' ' * (n - i) + '*' * (2 * i + 1))
    # Lower part of the diamond
    for i in range(n // 2, -1, -1):
        print(' ' * (n - i) + '*' * (2 * i + 1))
n = 9
print_diamond(n)
##############################################
#This program will take list of names and then print each name with a message.
names = ["Murtadha", "Ridha", "Mohammed"]

for i in range(len(names)):
    print(f"Hello {names[i]}.")
##############################################
#print trianlge with for loops
for i in range(6):
    print()
    for x in range(i):
        print("*", end="")
##############################################
#Make a program that will make multiplication table, and the result 
#Example 1x1 = 1, 1X2 = 2.
#This will continue until 10
for i in range(1, 11):
    for x in range (1, 11):
        z = i * x
        print(i, "*", x, " = ", z)
    print()    
##############################################
#Make a program that will guess a number, you have 3 tries, if the number is wrong, you lose.
guess_limit = 3
for i in range(guess_limit):
    guess = input( "Guess the number: ")
    guess_limit = guess_limit - 1
    if guess == 5:
        print("You have guessed the number.")
        break
    elif guess != 5 and guess_limit > 0:
        print("Try again.")
        print(f"You have (guess_limit) tries left")
        print("Sorry you lost.")
##############################################
#This program will make sure the user enter letters only for a name
name = (" ABCDEFGHIJKLMNOPQRSTUVWXYZ abcdefghijklmopqrstuvwxyz")

while True:
    user = input("Enter your name: ")
    for i in user:
        if i in name:
            pass
        else:
            print("Please enter letters only!")
            break
    if i in name:
        break
 
print(user)
#######################################################################################################
#######################################################################################################
#######################################################################################################
#Collections 
"""
This will ask the user to enter anything and it will count how many letter or number there is and 
put it in a dict
"""
from collections import Counter
user_input = input("Enter anything: ")
my_counter = Counter(user_input)
print(my_counter)

#I can also onyl look at the keys by typing print(mycounter.keys())
# printing the most common is by print(mycounter.most_common(1))
#######################################################################################################
#######################################################################################################
#######################################################################################################
# Errors, Try and except.
# that's how you can make program will only take int or to check if it's int 
number = input("Enter a number: ")

try:
    number = int(number)
    print("Yes, it's a number.")
except ValueError:
    print("No, that's not a number.")
############################################
#The use of finally
try:
    file = open('file.txt', 'r')
except FileNotFoundError:
    print("File not found. Please check the path.")
finally:
    file.close()  # Ensure the file is closed regardless of success or failure
############################################
#How to use try and except to exit a loop or program in general.
def process_list(numbers):
    for number in numbers:
        try:
            if number < 0:
                raise ValueError("Negative number found, exiting.")
            print(number)
        except ValueError as e:
            print(e)
            break  # Exit the loop on error
process_list([1, 2, 3, -4, 5])  
#############################################
#Using assert
#This program will continue normally, but if you did not enter a number it will stop
#and give you an error
number = input("Enter a number: ")

assert number.isdigit(), "You did not enter a valid number."

print(number)
##############################################
#
class ValueTooHighError(Exception):
    pass

def too_high(x):
    if x > 100:
        raise ValueTooHighError("The value you enterd it too high")
    
too_high(200)
#We can also do this
class ValueTooHigh(Exception):
    pass

def too_high(x):
    if x < 100:
        raise ValueTooHigh("The value you enterd it too high")
    else:
        print("The number you enterd is: ", x)
    
too_high(200)




#######################################################################################################
#######################################################################################################
#######################################################################################################
#itertools
from itertools import product
list1 = [input("Enter your name: ")]
list2 = ["is at school West Chester. ", input("Year of birth is: ")]
prod = product(list1, list2)
print(list(prod))
##############################################
# To print all possible of ordering of the list
from itertools import permutations
a = [1, 2, 3]
perm = permutations(a)
print(list(perm))
#we can also do this, perm = permutations(a, 2)
# where it will print the all possible two list
##############################################
#This will take a list and then a function and ask about the list for example if a number is smaller than 3
from itertools import groupby

def smaller_than_3(x):
    return x < 3

list1 = [1, 2, 3, 4]
group = groupby(list1, key=smaller_than_3)

for key, value  in group:
    print(key, list(value))
# We can also do it this way
list1 = [1, 2, 3, 4]
list2 = []
list3 = []
for i in list1:
    if i < 3:
        list2.append(i)
    else:
        list3.append(i)
print("True: ", list2, " False: ", list3)
############################################################################################
############################################################################################
############################################################################################
#Functions // lambda

add10 = lambda x: x + 10
print(add10(5))
#These two are same just different ways to write.
def add10(x):
    return x + 10
print(add10(5))
# we can also do this
mult = lambda x, y: x * y
print(mult(3, 4))
##############################################
# Using sorted and lambda
#sort by the the second element in each tuble in the list
my_list = [(1, 3), (-1, 2), (3, 1), (5, 4)]
sorted_my_list = sorted(my_list, key=lambda i: i[1])

print(my_list)
print(sorted_my_list)

##############################################
# Sort by age, then by name if ages are the same
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 30},
]
sorted_people = sorted(people, key=lambda x: (x['age'], x['name']))
print(sorted_people)
# Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 30}]

##############################################
# Sort by absolute value
numbers = [-5, 3, -2, 7, -1]
sorted_numbers = sorted(numbers, key=lambda x: abs(x))
print(sorted_numbers)  # Output: [-1, -2, 3, -5, 7]


##############################################
# # Sort in descending order
numbers = [1, 2, 3, 4, 5]
sorted_numbers = sorted(numbers, key=lambda x: x, reverse=True)
print(sorted_numbers)  # Output: [5, 4, 3, 2, 1]


##############################################
#  Sort by date
from datetime import datetime

dates = ["2023-08-01", "2022-12-31", "2024-01-01"]
sorted_dates = sorted(dates, key=lambda x: datetime.strptime(x, "%Y-%m-%d"))
print(sorted_dates)  # Output: ['2022-12-31', '2023-08-01', '2024-01-01']
############################################################################################
############################################################################################
############################################################################################
# import time
#The use of time.sleep can be used to make progeam pause for amount of int or float second until it's
#next action.
import time

for i in range(10, 0, -1):
    print(i)
    time.sleep(1)  # Pause for 1 second between each number

print("Happy New Year!")
############################################################################################
############################################################################################
############################################################################################
#Random
#This will generate random password mix of symbols, letters, and numbers.
import random 

big_letters = random.choice("ABCDEFGHIGKLMNOPQRSTUVWXYZ")
small_letters = random.choice("qwertyuiopasdfghjklzxcvbnm")
numbers = random.choice("1234567890")
symbols = random.choice("!@#$%^&*")

password = [big_letters, small_letters, numbers, symbols]

final_password = ""
for i in range(13):
    random_password = random.choice(password)
    final_password += random_password

print("Your random password is: ", final_password)

###########################################################################################
############################################################################################
############################################################################################
#time
#This is to control the time for the user take to answer a question
import time

max_score = 10.0

start_time = time.time()  # the way this work is by going line by line, it will calucate 
                          #start by going into first line
user_input = input("Enter a number: ")
end_time = time.time()       

#start time by defult will return the tiem since January 1, 1970 so in order to calucate it 
# we have to do thisway
time_taken = end_time - start_time  

score = max_score - float(time_taken)    

# Ensure score does not drop below 0
if score < 0:
    score = 0

print(f"You took {time_taken:.2f} seconds to answer.")
print(f"Your score is: {score:.2f}")

############################################################################################
############################################################################################
############################################################################################
#Simulate the jmp instruction in HLA in python
#first do this: pip install goto-statement
from goto import with_goto

@with_goto
def main():
    i = 0

    label .start
    print(f"Start of the program, i = {i}")
    
    i += 1
    if i < 3:
        goto .middle

    goto .end

    label .middle
    print(f"In the middle, i = {i}")
    
    goto .start  # Jump back to the start

    label .end
    print("End of the program")

main()
############################################################################################
############################################################################################
############################################################################################
#Working with excel files:
from openpyxl import Workbook, load_workbook

column_A = "A"
column_B = "B"
column_C = "C"
column_D = "D"

def excel_info(column, user_input):
    sheet[f"{column}{next_row}"] = user_input

book = load_workbook("new_workbook.xlsx")              #open the file
sheet = book.active                                
next_row = sheet.max_row + 1  #This is to make sure that whatever value I enter go to the next empty box
excel_info(column_A, "Enter your name: ")
excel_info(column_B, "Enter your Age: ")
book.save("new_workbook.xlsx")                         #close the file
############################################################################################
############################################################################################
############################################################################################








