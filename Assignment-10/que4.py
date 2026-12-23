# Que -> Write a program which accepts one number and prints all even number till that number

def PrintEven(No) :
    result = ""
    for i in range(2,No + 1) :  
        if (i % 2 == 0):
            result += str(i) + " "

    return result

def main() :
    Value = int(input("Enter a number : "))
    print(PrintEven(Value))

if __name__ == "__main__" :
    main()