# Que -> Write a program which accepts one Character and checks whether it is vowel or consonant 

def IsVowel(Char) :
    if Char.lower() in "aeiou" :
        return "Vowel"
    else :
        return "Consonant"


def main() :
    letter = input("Enter a Character : ")
    print(IsVowel(letter))

if __name__ == "__main__" :
    main()