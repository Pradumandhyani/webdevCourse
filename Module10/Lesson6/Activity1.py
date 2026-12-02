# Program to check if given number is prime or not

num=int(input("enter the number"))

# 10
# 2,3,5,7,

# isprime=True
# for i in range(2,num):
#     if num%i==0:
#         print("number is not a prime number")
#         isprime=False
#         break

# if isprime==True:
#     print("numer is a prime number")

for i in range(2,num):
    isprime=True
    for j in range(2,i):
        if i%j==0:
            isprime=False
            break
    if isprime==True:
        print(i)

# TC=O(n2)