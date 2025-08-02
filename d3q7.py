def q7(n,m):
    count=0
    a=n
    while(n>0):
        n=n//10
        count+=1
    print(count)
    o=((10**count*m)+a)
    print(o)
n=int(input("enter the number:"))
m=int(input("enter the second number:"))
q7(n,m)
