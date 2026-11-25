
"""
This code will ask the user to enter review ratings from 1 to 5 and then print the average rating.
"""

rating = 5
user_input_total = 0
total5 = 0
total4 = 0
total3 = 0
total2 = 0
total1 = 0
total = [total1, total2, total3, total4, total5]
average = 0

for i in range(5):
    user_input = int(input(f"Enter how many {rating} star review: "))
    user_input_total += user_input
    total[rating - 1] = ((user_input + total[rating - 1]) * rating) 
    rating -= 1

print(total)
for i in range(len(total)):
    average += total[i]
final_result = average / user_input_total
print(f"The average rating is: {final_result:.2f}")
    
