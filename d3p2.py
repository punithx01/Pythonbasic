def count(a):
    t=a
    c=0
    if(a<0):
        a=-1*a
    else:
        while(a>0):
                a=a//10
                c+=1
        return c
a=int(input("enter the number : "))
print(count(a))