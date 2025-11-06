number = int(input("Enter a number: "))
name = ""
if number == 1:
    name = "Monday"
elif number == 2:
    name = "Tuesday"
elif number == 3:
    name = "Wednesday"
elif number == 4:
    name = "Thursday"
elif number == 5:
    name = "Friday"
elif number == 6:
    name = "Saturday"
elif number == 7:
    name = "Sunday"
else:
    name = None
if name:
    print(f"The day is {name}")
else:
    print("Incorrect input")