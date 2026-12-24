# Que -> Write a program which accepts length and width of rectangle and prints area

def RectangleArea(Length,Width) :
    Area = Length * Width
    return Area

def main():
    Length = int(input("Enter length of rectangle : "))
    Width = int(input("Enter width of rectangle : "))

    print("Area of Rectangle is : ",RectangleArea(Length,Width),"sq.unit")

if __name__ == "__main__" :
    main()