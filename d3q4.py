
def q4(n,m):
    add=m
    count=0
    while(m>0):
        m=m//10
        count+=1
    print(count)
    a=count
    while(count>0):
        n=n//10
        count-=1
    o=10**a*n+add
    print("the 4 th op",o)
n=int(input("enter the 1st  number :"))
m=int(input("enter the number :"))
q4(n,m)

