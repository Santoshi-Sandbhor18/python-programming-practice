# Que -> Write a lambda fumction which accepts one number and returns True if number is odd otherwise False

IsOdd = lambda No : (No % 2 != 0)

def main() :
    
    Value = int(input("Enter a number : "))

    print("Number is Odd :",IsOdd(Value))

if __name__ == "__main__" :
    main()