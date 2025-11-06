# 9 zad
n = int(input('Enter n: '))
today = input("Today is ")
dayOfTheWeek = 0
if today == "monday":
    dayOfTheWeek = 1
elif today == "tuesday":
    dayOfTheWeek = 2
elif today == "wednesday":
    dayOfTheWeek = 3
elif today == "thursday":
    dayOfTheWeek = 4
elif today == "friday":
    dayOfTheWeek = 5
elif today == "saturday":
    dayOfTheWeek = 6
elif today == "sunday":
    dayOfTheWeek = 7
else:
    print("This day of the week does not exist")
dayAfterN = (n+dayOfTheWeek)%7
if dayAfterN == 1:
    print(f"After {n} days it will be monday")
elif dayAfterN == 2:
    print(f"After {n} days it will be tuesday")
elif dayAfterN == 3:
    print(f"After {n} days it will be wednesday")
elif dayAfterN == 4:
    print(f"After {n} days it will be thursday")
elif dayAfterN == 5:
    print(f"After {n} days it will be friday")
elif dayAfterN == 6:
    print(f"After {n} days it will be saturday")
elif dayAfterN == 7 or n+dayOfTheWeek == 7:
    print(f"After {n} days it will be sunday")


