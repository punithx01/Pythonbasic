#23. Write a Program to check whether the number is Spy Number or Not.
def sum(n):
    sum=0
    while(n>0):
        sum=sum+n%10
        n//=10
    print("sum",sum)
    return sum
def product(n):
    p=1
    while(n>0):
        p=p*(n%10)
        n=n//10
    print("product :",p)
    return p
def spy(n):
    if(sum(n)==product(n)):
        return "it is a spy number"
    else:
        return "it is not a spy number"
'''n=int(input("enter the number to find spy number or not :"))
print(spy(n))'''
#-------------------------------------------------------------------------------------------
#24 Write a Program to check whether the number is Happy Number or Not
def count(n):
    c=0
    while(n>0):
        n//=10
        c+=1
    return c
def find(n):
    sum=0
    while(n>0): 
        sum=(n%10)**2+sum
        n=n//10
    return(sum)
def happyn(n):
    n1=n
    while(n>6):
        n=find(n)
    else:
        if(n==1):
           print(n1)
'''for i in range(1,100,1):
    happyn(i)'''
#1, 7, 10, 13, 19, 23, 28, 31, 32, 44, 49, 68, 70, 79, 82, 86, 91, 94, 97, 100
#---------------------------------------------------------------------------------------------
#25Write a Program to check whether the number is Sunny Number or Not.
def ps(n):
    if(n%n**0.5==0):
        return "perfectnum"
    else:
        return"not prefectnum"
def sunny(n):
    if(ps(n+1)=="perfectnum"):
        return "it is a sunny number "
    else:
        return "not a sunny number"
'''n25=int(input("enter the number to check it is sunny number or not :"))
print(sunny(n25))'''
#-----------------------------------------------------------------------------------------------------
#26. Write a Program to check whether the number is Disarium Number or Not.
def count(n):
    c=0
    while(n>0):
        c+=1
        n=n//10
    return c
def disarium(n):
    n1=n
    c=count(n)
    sum=0
    a=0
    while(n>0):
        a=n%10
        sum=a**c+sum
        c-=1
        n//=10
    if(sum==n1):
        return "the number is disarium "
    else:
        return "the number is not disraium"
'''n26=int(input("enter the number to find the disarium :"))
print(disarium(n26))'''
#-----------------------------------------------------------------------------------------------
#27. Write a Program to check whether the number is a Pronic Number or Not. 
def pronic(n):
    for i in range(2,n,1):
        if(i*(i-1)==n):
            return "it is pronic number "
    return "it is not a pronic number"
'''n27=int(input("enter the number to check the pronic or not  "))
print(pronic(n27))'''
#---------------------------------------------------------------------------------------------------------
 #28Write a Program to check whether the number is a Trimorphic Number or Not. 
def trimorphic(n):
    return"the number is trimorphic " if(n**3%10**count(n)==n)else "the number not  is trimorphic "
#n28=int(input("enter the number to check trimorphic or not :"))
#print(trimorphic(n28))
#-------------------------------------------------------------------------------------------------------
#29 Write a Program to check whether the number is an Evil Number or Not.
def dectobin(n):
    o=0
    i=1
    while(n>0):
        o=o+(n%2)*i
        i=i*10
        n=n//2
    return(o)
def check(n):
    n=dectobin(n)
    count=0
    while(n>0):
        if(n%10==1):
            count+=1
        n=n//10
    return(count)
def eviln(n):
    return "it is a evil number"if(check(n)%2==0)else "not a evil number"

n29=int(input("enter the number to find the evil number or not :"))
print(eviln(n29))
#---------------------------------------------------------------------------------------------------------------

    


