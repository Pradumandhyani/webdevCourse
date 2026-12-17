# Take input from the user
number = int(input("Enter your number: "))

# Store the original number for comparison later

# 142356
# digit=6
# rev=6
# number=14235
# digit=5
# rev=65
# 1423
# 6

# 1441
# 252
# 2333443332


original_number = number
reversed_number = 0
# Reverse the number
# 2552
# digit=2552%10=2
# rev=0*10+2=2
# 2552//10=255
# digit=255%10=5
# rev=2*10+5=25
# 255//10=25
# digit=5
# rev=25*10+5=255
# 25//10
# 2
# digit=2
# rev=255*10+2=2552
# num2//10=0
while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10

# Check if the original number and the reversed number are the same
if original_number == reversed_number:
    print(f"{original_number} is a palindrome")
else:
    print(f"{original_number} is not a palindrome")