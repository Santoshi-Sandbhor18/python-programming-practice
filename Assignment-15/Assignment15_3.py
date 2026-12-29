# Que -> Write a lambda function using filter() which accepts a list of numbers and returns a list of odd numbers

IsOdd = lambda No : (No % 2 != 0)

ListEven = lambda Data : list(filter(IsOdd , Data))

def main() :

    Data = list(map(int,input("Enter list of numbers :").split()))

    Result = ListEven(Data)

    print("Odd numbers are :",Result)

if __name__ == "__main__" :
    main()