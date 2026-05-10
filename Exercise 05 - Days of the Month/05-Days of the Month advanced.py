## Exercise 5: Days of the Month - 30 Marks

#store number of days for each month
months = {
    1:31,
    2:28,
    3:31,
    4:30,
    5:31,
    6:30,
    7:31,
    8:31,
    9:30,
    10:31,
    11:30,
    12:31}
#Asking enter the month number
month = int(input("Enter a month:"))
#Checking if the month number is valid
if month in months:
#checking the leap year
    if month == 2:
        leap = input("Is it a leap year?(yes/no):").lower
        if leap == "yes":
            print("february has 29 days.")
        else:
            print("February has 28 days.")
    else:
        print(f"this month has {months[month]} days.")
else:
    print("Invalidn month number")