## Exercise 6: Brute Force Attack - 30 Marks

#Defining the correct password
correct_password ="12345"
#Asking the user to enter the password
while True:
    password=input("Enter password : ")
    if password == correct_password:
        print("welcome")
        break
    else:
        print("incorrect password,try again")