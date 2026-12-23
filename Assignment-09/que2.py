# Que2 -> Write a program which contains one function ChkGreater() that accepts two numbers
# and prints the greater number

def ChkGreater(Val1, Val2) :

    if (Val1 > Val2) :
        return Val1
    else :
        return Val2
    
def main() :
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    print(ChkGreater(No1, No2),"is greater")

if __name__ == "__main__" :
    main()