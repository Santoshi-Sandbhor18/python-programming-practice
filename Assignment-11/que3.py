# Que -> Write a program which accepts one number and prints sum of digits

def Summation(Value) :
    Sum = 0

    if (Value == 0) :
        Sum = 0

    while(Value != 0) :
        Digit = Value % 10
        Sum = Sum + Digit
        Value = Value // 10

    return Sum

def main() :
    No = int(input("Enter a number : "))
    print(Summation(No))

if __name__ == "__main__" :
    main()
    