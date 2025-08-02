#37. Write a program to find out all Abundant numbers present within a given range. 
def abundant(n):
    sum=1
    for i in range(2,n,1):
        if(n%i==0):
            sum=sum+i
    if(sum>n):
        print(n)
s=int(input("enter the number to start from = "))
e=int(input("enter the end number = "))
for i in range (n37,m37+1,1):
    abundant(i)
