# Que -> Write a lambda fumction which accepts one number and returns True if number is even otherwise False

IsEven = lambda No : (No % 2 == 0)

def main() :
    
    Value = int(input("Enter a number : "))

    print("Number is Even :",IsEven(Value))

if __name__ == "__main__" :
    main()