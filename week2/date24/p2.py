def product(n):
    p=1
    if(len(n)==0):
        return 0
    for i in range(len(n)):
        p=n[i]*p
    return p
a=int(input("enter the number :"))
n=[]
for i in range(1,a+1):
    n.append(i)
print(n)
print(product(n))


