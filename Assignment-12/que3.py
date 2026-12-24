# Que -> Write a program which accepts two numbers and prints addition, substraction, multiplication and division 

def Addition(No1, No2) :
    return No1 + No2

def Substraction(No1, No2) :
    return No1 - No2

def Multiplication(No1, No2) :
    return No1 * No2

def Division(No1, No2) :
    if (No2 == 0):
        return "Division by zero is not possible"
    return No1 / No2

def main() :
    Value1 = int (input("Enter first number : "))
    Value2 = int (input("Enter second number : "))

    print("Addition is : ",Addition(Value1,Value2))
    print("Substraction is : ",Substraction(Value1,Value2))
    print("Multiplication is : ",Multiplication(Value1,Value2))
    print("Division is : ",Division(Value1,Value2))

if __name__ == "__main__" :
    main()