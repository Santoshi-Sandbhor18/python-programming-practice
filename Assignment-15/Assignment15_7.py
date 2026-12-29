# Que -> Write a lambda function using filter() which accepts a list of strings and return list of strings having length greater than five

StringLen = lambda A : len(A) > 5

StringList = lambda Data : list(filter(StringLen , Data))

def main() :
    String = list(input("Enter the Strings :").split())

    Result = StringList(String)

    print("String with length graeter than 5 are :",Result)

if __name__ == "__main__" :
    main()