# Que -> Write a lambda Function using map() which accepts a list of numbers and returns a list of squares of each number

Square = lambda No : No ** 2
        
ListSq = lambda Data : list(map(Square , Data))

def main() :
    Data = list(map(int,input("Enter list of numbers :").split()))

    Result = ListSq(Data)

    print("Squares :",Result)

if __name__ == "__main__" :
    main()