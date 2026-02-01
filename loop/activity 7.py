#Write a Python program to check whether a number is a prime number or not prime number. use conditioner statements and loops?
n = int(input("enter your number : "))
if n== 0  or n==1:
    print("not a prime number")
else:
    for i in range(2, n):
        if n% i==0:
            print("not a prime number")
            break
        else:
            print("prime number  ")
            break
            