#Write a program which accept one number and prints whether it is a Prime number.

def main():
    Num = int(input("Enter a Number"))
    
    
    if(Num % 2 != 0 and Num % 3 != 0):
        print("Prime")
    else:
        print("Not Prime")        
    


if __name__ == "__main__":
    main()