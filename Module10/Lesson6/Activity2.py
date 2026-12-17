# [2=true,3=true,4=true]

# p=2

# prime[4]=False
# prime[6]=false
# prime[8]=false
# p=3
# prime[9]=false
# prime[12]=False
# p=4
# arr=[2,3,4,5,6,21]
def SieveOfEratosthenes(num):
    prime = [True for i in range(num+1)]
    p = 2
    while (p * p <= num):
        if (prime[p] == True):
            for i in range(p * 2, num+1, p):
                prime[i] = False
        p += 1

    for p in range(2, num+1):
        if prime[p]:
            print(p)

# O(n)*log(n)=O(nlog(n))
# SC=O(n)

num = int(input("Enter a number"))
print("Following are the prime numbers smaller")
print("than or equal to", num)
SieveOfEratosthenes(num)
# num=6

# 4=False
# 6=False