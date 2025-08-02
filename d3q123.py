print(" 1st one output ",1234%10)
print("2nd one output",1234//10)

def q3(n,m):
    add=m
    count=0
    a=0
    if(n<0):
        a=-1*n
        print(a)
    while(m>0):
        m=m//10
        count+=1
    print(count)
    o=((10**count*a)+add)
   
    if(n<0):
        o=-1*o
    print(o)
    

n=int(input("enter the 1st  number :"))
m=int(input("enter the number :"))
q3(n,m)


