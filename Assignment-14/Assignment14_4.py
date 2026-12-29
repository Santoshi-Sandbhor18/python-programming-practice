# Que -> Write a lambda function which accepts two numbers and returns minimum number

MinNo = lambda A, B : A < B

def main() :
    
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))
    
    if (MinNo(No1, No2)) :
            print(No1,"is minimum number")
    else :
            print(No2,"is minimum number")

if __name__ == "__main__" :
    main()