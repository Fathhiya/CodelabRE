## Exercise 4: Primitive Quiz - 30 Marks

#Dictionary of countries and their capitals
info = {
    "France": "paris",
    "Hungary": "Budapest",
    "Italy": "Rome",
    "Spain": "Madrid",
    "Greece": "Athens",
    "Ireland": "Dublin",
    "Switzerland": "Bern",
    "Belgium": "Brussels",
    "Finland": "Helsinki",
    "Lithuania": "Vilinius"
}
#variable for  marks
marks = 0
#Asking the questions
for country, capital in info.items():
    answer = input(f"What is the capital of {country}? ")
#Ignoring capitalization
if answer.lower()==capital:
    print("Correct")
    marks+=1
else:
    print("WRONG,the correct answer is {capital.capitalize()}")

print(f"\nYour final score is {marks}/10")