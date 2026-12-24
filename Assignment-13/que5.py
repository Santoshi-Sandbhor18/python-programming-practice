# Que -> Write a program which accepts marks and Display grade
# Condition :
#   >= 75 -> Distinction
#   >=60 -> First Class
#   >=50 -> Second Class
#   <50 -> Fail


def Grade(Value) :
    if (Value >= 75) :
        return "Distinction"
    elif (Value >= 60) :
        return "First Class"
    elif (Value >= 50) :
        return "Second Class"
    else :
        return "Fail"

def main() :
    Marks = int(input("Enter Marks : "))
    print(Grade(Marks))

if __name__ == "__main__" :
    main()

    