def power(a,b):
    s=a
    i=1
    while(i<b):
        p=s*a
        s=p
        i+=1
    return s
a=int(input("enter the number to find the root of :"))
b=int(input("enter the  poer to find :"))
print("the ",a,"to the power of ",b,"is :",power(a,b))