# Write a program which accepts a number and prints Sum of digit.

def main():

    print("Enter a number : ")
    Num = int(input())
    temp = Num
    Sum = 0

    #for digit in Num:
    #    if digit.isdigit():

    #        Sum = Sum + int(digit)

    #print("The Sum of digit is : ", Sum)

    while temp > 0:

        digit = temp % 10
        Sum = Sum + digit
        temp = temp // 10

    print("Addition of digit is : ", Sum)
    



if __name__ == "__main__":
    main()