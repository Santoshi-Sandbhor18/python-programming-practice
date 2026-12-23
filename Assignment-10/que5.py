# Que -> Write a program which accepts one number and prints all odd numbers till that number


def PrintOdd(No) :
    result = ""
    for i in range(1,No + 1,2) :  
        if (i % 2 != 0):
            result += str(i) + " "

    return result

def main() :
    Value = int(input("Enter a number : "))
    print(PrintOdd(Value))

if __name__ == "__main__" :
    main()