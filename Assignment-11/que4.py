# Que -> Write a program which accepts one numbervand prints reverse of that number

def Reverse(Value) :
    Rev = 0
    if(Value == 0) :
        Rev = 0

    while (Value != 0) :
        Digit = Value % 10
        Rev = Rev * 10 + Digit
        Value = Value // 10


    return Rev

def main() :
    No = int(input("Enter a number : "))
    print(Reverse(No))

if __name__ == "__main__" :
    main()