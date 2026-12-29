# Que -> Write a lambda function which accepts one number and returns cube of that number

Cube = lambda No :(No**3)


def main() :
    Value = int(input("Enter a number :"))

    print("Square of number :",Cube(Value))


if __name__ == "__main__" :
    main()