# To find factors of user input
 

 
# Taking input from the user
number = int(input("Enter your number to find it's factors: "))
 
for i in range(1, number + 1):
       if number % i == 0:
           print(i)

