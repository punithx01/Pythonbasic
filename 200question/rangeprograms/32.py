# Write a program to find out all perfect square numbers present within a given range
def perfectnum(n):
    if(n%n**0.5==0):
        print(n)
n32=int(input("enter the number to start from = "))
m32=int(input("enter the end number = "))
for i in range (n32,m32+1,1):
    perfectnum(i)
    