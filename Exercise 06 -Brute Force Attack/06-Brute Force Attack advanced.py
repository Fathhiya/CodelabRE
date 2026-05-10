## Exercise 6: Brute Force Attack - 30 Marks

#defining the correct password
correct_password="12345"
#setting a limit
max_attempts=5
# Loop allowing a fixed number of tries
for attempt in range(1,max_attempts+1):
    password =input("enter password: ")
    if password==correct_password:
        print("WELCOME")
        break
    else:
        remaining=max_attempts-attempt
        if remaining>0:
            print(f"Incorrect password you have {remaining}attempts left")
        else:
            print("incorrect password no attempts left")
if password!=correct_password:
    print("security alert!")