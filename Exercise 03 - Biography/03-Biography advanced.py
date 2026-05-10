## Exercise 3: Biography - 25 Marks

#Input from user
name=input("Enter your name :")
hometown=input("Enter your hometown :")
#age check loop
while True:
    age_input=input("Enter your age:")
    if age_input.isdigit():
        age=int(age_input)
        break
    else:
        print("please enter a valid age")
#Add to dictionary
bio={
    "Name":name,
    "Hometown":hometown,
    "Age":age,
}
#result
print(f"\nName:{bio['Name']}\nHometown:{bio['Hometown']}\nAge:{bio['Age']}")