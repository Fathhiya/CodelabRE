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
#Asking the user to enter the month number
month = int(input("Enter your month:"))
#Checking if the month number is valid
if 1 <= month <= 12:
    print(f"Month {month} has {months[month]} days.")
else:
    print("invalid month number")