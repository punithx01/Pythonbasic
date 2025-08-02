def pow(a,b):
    g=a
    for i in range(1,b,1):
        p=g*a
        g=p
    return(p)
a=int(input("enter the number in base:"))
b=int(input("enter the exp number :"))
print(pow(a,b))