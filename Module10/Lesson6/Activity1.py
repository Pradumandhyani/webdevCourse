# Program to check if given number is prime or not

num=int(input("enter the number: "))

def isprime(n):
    isprime=True
    for i in range(2,n):
        if n%i==0:
            isprime=False
            break

    if isprime==True and ispalindrome(n)==n:
        print("palindromic prime number-",n)

def ispalindrome(number):  
    original_number = number
    reversed_number = 0
# Reverse the number
    while number > 0:
        digit = number % 10
        reversed_number = reversed_number * 10 + digit
        number //= 10
    return reversed_number

for i in range(2,num+1):
    isprime(i)

# tc=O(n)*O(n)=O(n^2)
