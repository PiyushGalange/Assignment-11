# Wrtie a program to accept one number from user and print whether it is palimdrom or not

def main():

    Num = int(input("Enter a Number : "))

    First_Num = Num
    Reverse = 0

    while Num > 0:
        Temp = Num % 10
        Reverse = Reverse * 10 + Temp
        Num = Num // 10

    if(Reverse == First_Num):
        print("Number is a Palimdorme")
    else:
        print("Number is not a Palimdrome")



if __name__ == "__main__":
    main()