# Program to find if a number is Armstrong number

n=151

length=len(str(n))
temp=n
# n2=9567
sum=0
while n>0:
   rem=n%10
   sum= sum+rem**length
   n=n//10
if(sum==temp):
   print("armstromg number")
else:
   print("not armstrong")



# Take input from the user
# number = int(input("Input your number: "))

# digits = len(str(number))
 
# # Initialize result variable
# resultNumber = 0

# temp = number
# while temp > 0:
#    digit = temp % 10
#    resultNumber += digit ** digits
#    temp //= 10
 
# # display the result
# if number == resultNumber:
#    print(number,"is an Armstrong number")
# else:
#    print(number, "is not an Armstrong number")
