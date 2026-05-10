## Exercise 10: Is it even? - 35 Marks

def check_even_odd(number):
    #checking if the given number is even or odd
    if number % 2 == 0:
        return "the number is even"
    else:
        return "the number is odd"

def main():
    #Asking the user to enter a number
    num = int(input("Enter a number:"))
    result = check_even_odd(num)
    print(result)

if __name__ == "__main__":
    main()