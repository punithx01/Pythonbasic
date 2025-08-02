# Write a program to find out all primes numbers present within a given range. 
def prime(n):
    c=1
    for i in range(2,n+1,1):
        if(n%i==0):
            c=c+1
    if(c==2):
        print(n)
n31=int(input("enter the number to start from = "))
m31=int(input("enter the end number = "))
for i in range (n31,m31+1,1):
    prime(i)