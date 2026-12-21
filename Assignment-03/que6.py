import sys

def main():
    value = eval(input("Enter a value : "))
    print("Type of Value : ",type(value))
    print("Memory Address of Value : ",id(value))
    print("Size in bytes of value : ",sys.getsizeof(value))

if __name__ == "__main__":
    main()