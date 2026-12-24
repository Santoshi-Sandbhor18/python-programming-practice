# Que -> Write a program which accepts radius of circle and prints area of circle

def CircleArea(Radius,PI = 3.14) :
    Area = PI * Radius *Radius
    return Area

def main() :
    Radius = int(input("Enter Radius of circle : "))
    print("Area of circle is : ",CircleArea(Radius),"sq.unit")

if __name__ == "__main__" :
    main()