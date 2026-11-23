# Program to find HCF/GCD
 
# Enter 2 numbers
num1 = int(input("Enter number one : "))
num2 = int(input("Enter number two : "))
  
if num1 < num2:
    smaller = num1
else:
    smaller = num2

# Check every number from 1 up to the smaller number

for i in range(1, smaller + 1):
    if (num1 % i == 0) and (num2 % i == 0):
        hcf = i

print("The HCF is:", hcf)

# 18%12=6
# h=12
# s=6

# 12=>1,2,3,4,6,12
# 24=>1,2,3,4,6,8,12,24
