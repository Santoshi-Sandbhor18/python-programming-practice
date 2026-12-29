# Que -> Write a lambda function which accepts one number and returns square of that number

Square = lambda No :(No**2)

def main() :
    Value = int(input("Enter a number :"))

    print("Square of number :",Square(Value))


if __name__ == "__main__" :
    main()