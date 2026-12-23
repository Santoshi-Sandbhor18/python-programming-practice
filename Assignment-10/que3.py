# Que -> Write a program which accepts one number and prints factorial of that number

def Factorial(No) :
    if (No == 0):
        return 1
    
    result = 1
    for i in range (1,No + 1) :
        result = result * i

    return result

def main() :
    Value = int(input("Enter a number : "))
    print(Factorial(Value))

if __name__ == "__main__" :
    main()