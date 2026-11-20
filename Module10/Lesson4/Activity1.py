# Program to find if a number is Armstrong number
 
# Take input from the user
number = int(input("Input your number: "))
 
# Calculate number of digits
# 153="153"
digits = len(str(number))
 
# Initialize result variable
resultNumber = 0
 
# find the sum of the a^digits of each digit
# n=153
# armstrong=1^3+5^3+3^3 => 1*1*1+5*5*5+3*3*3=>1+125+27=>153

# 153

temp = number
while temp > 0:
   digit = temp % 10
   resultNumber += digit ** digits
   temp //= 10
 
# display the result
if number == resultNumber:
   print(number,"is an Armstrong number")
else:
   print(number, "is not an Armstrong number")


# temp=153
# digit=153%10=>3
# resultNumber += 3**3=>27
# temp=temp//10=153//10=>15

# digit =15%10=>5
# resultnumber=27+5**3=>27+125
# temp=tenmp//10=>15//10=>1