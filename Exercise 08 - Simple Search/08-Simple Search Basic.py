## Exercise 8: Simple Search - 30 Marks

#list of names
names = ["Jake","Zac", "Ian", "Ron", "Sam", "Dave"]
#Name to find
search = "Sam"
#Checking the name in the list
for name in names:
    if name== search:
        print("sam is here")
        break
else:
    print("sam is not here")
