def perfectsq(n):
    if(n%n**0.5==0):
        print("it is perfect square number")
    else:
        print("not a perfect square number")
'''n12=int(input("enter the number to check perfect square or not :"))
perfectsq(n12)'''
#---------------------------------------------------------------------------------------------
#Write a program to check whether a given number is an Armstrong number or not. 
def armstrong(n):
    if(n<0):
        n=n*-1
    n1=n
    n2=n
    count=0
    while(n1>0):
        n1=n1//10
        count+=1
    a=0
    o=0
    while(n>0):
        a=n%10
        o=o+a**count
        n=n//10
    return "it is armstrong number" if(o==n2) else "not armstrong number" 

'''n13=int(input("enter the Armstrong number:"))
print(armstrong(n13))'''
#-----------------------------------------------------------------------------------------
#15 Write a program to check whether a given number is a strong number or not.
def fact(n):
    f=1
    i=1
    while(i<=n):
        f=i*f
        i+=1
    return(f)
def strongn(n):
    nm=1
    if(n<0):
        n=-1*n
        nm=-1
    a=0
    n1=n
    o=0
    while(n>0):
        a=n%10
        o=fact(a)+o
        n=n//10
    return "strong number"if(o==n1)else "not a strong number"
'''n15=int(input("enter the number to find strong number or not :"))
print(strongn(n15))'''
#-----------------------------------------------------------------------------------------------
#16Write a program to check whether a given number is a perfect number or not.
def perfectn(n):
    o=1
    for i in range (2,n,1):
        if(n%i==0):
            o=o+i
    return "it is a prefect number"if(o==n) else "not a prefect number"
'''n16=int(input("enter the number to find strong number or not :"))
print(perfectn(n16))'''
#-----------------------------------------------------------------------------------------
#17. Write a program to check whether a given number is a Harshad number or not. 
def harshadn(n):
    n1=n
    sum=0
    while(n>0):
        a=n%10
        sum=sum+a
        n=n//10
    return"it is a harshad number "if(n1%sum==0) else "it is not a harshad number "     
'''n17=int(input("enter the number to find strong number or not :"))
print(harshadn(n17))'''
#------------------------------------------------------------------
#18. Write a program to check whether a given number is an Abundant number or not. 
def abundant(n):
    i=1
    sum=0
    while(i<n):
        if(n%i==0):
            sum=sum+i
        i+=1
    return "is abudant " if(sum>n) else "not abudant "
'''n18=int(input("enetr the number to find the abudant or not :"))
print(abundant(n18))'''
#-----------------------------------------------------------------------------------
#19 n Automorphic number or not.
def count(n):
    count=0
    while(n>0):
        n=n//10
        count+=1
    return count
def automorphic(n):
    p=count(n)
    if(n**2%10**p==n):
        return " it is automorphic"
    else:
        return " not automorphic"
'''n19=int(input("enter the number to chech the number is automorphic or not:"))
print(automorphic(n19))'''
#--------------------------------------------------------------------------------
#20. Write a Program to check whether the number is Magic Number or Not.
def sum(n):
    sum=0
    while(n>0):
        a=n%10
        sum=sum+a
        n=n//10
    return sum
##print(sum(81))
def power(n):
    a=sum(n)
    while(a>9):
        a=sum(a)
    if(a==1):
        return("power number")
    else:
        return("not a power number ")
'''n20=int(input("enter the number to find it is power no are not ="))
print(power(n20))'''
#-------------------------------------------------------------------------------------------------
#21 Write a program to check whether a given number is Friendly pair or not.
#220 =1, 2, 4, 5, 10, 11, 20, 22, 44, 55, and 110. They add up to 284.
#284 are 1, 2, 4, 71, and 142. They add up to 220.
def sumfp(n):
    sum=1
    for i in range (2,n,1):
        if(n%i==0):
            sum=sum+i
    return sum
def friendly(n,m):
    if(sumfp(m)==n and sum(n)==m):
        print("the number is friendly pair :")
    else:
        print("the number is not  friendly pair :")
'''n21=int(input("enter the number to check the friendly pair or no :t"))
m21=int(input("enter the number to check the friendly pair or not:"))
friendly(n21,m21)'''
#------------------------------------------------------------------------------------------------
#22 Write a Program to check whether the number is Neon Number or Not. 
def neonn(n):
    return"neonn number" if sum(n*2)==n else "not a nenon number"    
n22=int(input("enter the number to find the number is neonn are not :"))
print(neonn(n22))

