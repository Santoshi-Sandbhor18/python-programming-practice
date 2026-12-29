# Que -> Write a lambda function which accepts two numbers and return addition

Addition = lambda A, B : A + B

def main() :
    
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    print("Addition is :",Addition(No1, No2))

if __name__ == "__main__" :
    main()