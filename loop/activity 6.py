#Write a Python program that prints the r positive integers? You can use for loop or while loop
# using for loop
n= int(input("enter your  : "))
print("multiplication table for",n)

for i in range(1,11):
    results = i*n
    print(n ,"*",i ,"=",results
    )



#using while

w = int(input("Enter your number: "))
print("Multiplication table for", w)

a = 1
while a <= 10:
    result = w * a
    print(w, "*", a, "=", result)
    a += 1
