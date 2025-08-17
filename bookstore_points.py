# Pseudocode:
# Ask the user how many books they purchased this month.
# Use if-elif statements to check how many points they earned:
# - 0 books = 0 points
# - 2 books = 5 points
# - 4 books = 15 points
# - 6 books = 30 points
# - 8 or more books = 60 points
# Show the points they earned based on their input.
# Ask how many books the user purchased
books = int(input("How many books did you purchase this month? "))

# Determine points earned
if books == 0:
    points = 0
elif books == 2:
    points = 5
elif books == 4:
    points = 15
elif books == 6:
    points = 30
elif books >= 8:
    points = 60
else:
    points = 0

# Show result
print(f"You earned {points} points.")