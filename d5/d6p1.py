
n= int(input("enter the number :"))
def prime(n):
    c=1
    for i in range(2,n//2+1,1):
        if(n%i==0):
            c+=1
    return "prime"if(c==1) else "not a prime " 
l=0
if(prime(n)=="prime"):
    print(n)
    l=n
a=0
for i in range(2,n//2+1,1):
    if(n%i==0):
        #print(i)
        if(prime(i)=="prime"):
            print(i)
            if(i>l):
                l=i
print("largest",l)
            
            

    