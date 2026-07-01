# Write a program which accepts one number and prints it reverse

def main():

    Num = int(input("Enter a number : "))
    Reverse = 0
    print("Reverse number is : ")
    while Num > 0:

        temp = Num % 10
        Reverse = Reverse * 10 + temp        
        Num = Num // 10        
    
    print(Reverse)



if __name__ == "__main__":
    main()