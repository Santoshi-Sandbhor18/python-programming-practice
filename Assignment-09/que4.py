# Que -> Write a program which accepts one munber and prints cube of that number

def Cube(Value) :
    return Value * Value * Value

def main() :
    x = int(input("Enter a number : "))

    print("Cube of number is : ",Cube(x))

if __name__ == "__main__" :
    main()