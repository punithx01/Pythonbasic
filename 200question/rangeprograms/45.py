#45. Write a Program to Find out all Pronic numbers present within a given range.
def pronic(n):
    if (n==0):
        print(n)
    for i in range(n):
        if(i*(i+1)==n):
            print(n)
n45=int(input("enter the number to start from = "))
m45=int(input("enter the end number = "))
for i in range (n45,m45+1,1):
    pronic(i)
