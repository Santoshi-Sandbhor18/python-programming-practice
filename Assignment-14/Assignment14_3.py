# Que -> Write a lambda function which accepts two numbers and returns maximum number

MaxNo = lambda A, B : A > B 

def main() :
    
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    if (MaxNo(No1, No2)) :
        print(No1,"is maximum number")
    else :
        print(No2,"is maximum number")
    
    
if __name__ == "__main__":
    main()