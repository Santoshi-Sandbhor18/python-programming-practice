# Que -> Write a lambda function which accepts one number and returns True if divisible by 5

IsDivisibleBy_5 = lambda A : A % 5 == 0

def main() :
    
    No = int(input("Enter a number :"))

    if(IsDivisibleBy_5(No)) :
        print(No,"is divisible by 5")
    else :
        print(No,"is not divisible by 5")

if __name__ == "__main__" :
    main()