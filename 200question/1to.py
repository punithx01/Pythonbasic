#1. Write a program to the sum of n natural numbers. 
def natural(n):
    if n>0:
        sum=0
        for i in range(0,n+1,1) :
            sum=sum+i
        return sum
"""n=int(input("enter a no:"))
print("the sum of natural no :",natural(n))"""
#----------------------------------------------------------------------
#2. Write a program to compute 1/n!. 
def fact(n):
    f=1
    if(n<=0):
        return "enter the correct number or grater than 0 "
    while n>0:
        f=f*(n)
        n-=1
    print("the insde the factorial function:",f)
    return f
'''n1=int(input("enter a  fact no:"))
print(1,"/",fact(n1)," of n is :",1/fact(n1))'''

#-------------------------------------------------------------------------------
# #3. Write a program to compute x^n/n!. 

def power(x,n):
    c=x
    if(x==0|n==0):
        print("enter the greater than 0 ")
    if(n==0):
        return 1
    else:
        for i in range(1,n):
            c=c*x
        print("the number inside the power function  is",c)
        return c
'''x=int(input("enter the n or base value :"))
n3=int(input("enetr the power or fact oe exp value :"))
print("the ",power(x,n3),"/",fact(n3), " is:",power(x,n3)/fact(n3))'''
#------------------------------------------------------------------------------------
#4 Write a program to count the number of digits in an integer. 
def cdigit(n):
    if(n<0):
        n=n*-1
    if(n==0):
        return 1
    c=0
    while(n>0):
        n=n//10
        c+=1
    return c
'''n4=int(input("enter the number to count digit:"))
print("the number of digits in  the entered dnumber ",n4,"is :",cdigit(n4))'''
#-----------------------------------------------------------------------------------------
#5Write a program to sum all digits of a number.
def sumd(n):
    b=0
    sum=0
    while(n>0):
        b=n%10
        sum=sum+b
        n//=10
    return sum
'''n5=int(input("enter the number :"))
print("the sum of the digits in a number",n5,"is:",sumd(n5))'''
#--------------------------------------------------------------------------------    
#6. Write a program to reverse a given number. 
def revrese(n):
    nm=0
    if(n<0):
        n=n*-1
        nm=1
    a=0
    rev=0
    while(n>0):
        a=n%10
        rev=rev*10+a
        n//=10
    return -1*rev if nm else rev
'''n6=int(input("enter the number to reverse :" ))
print("the reversd number of the ", n6, "is:",revrese(n6))'''
#---------------------------------------------------------------------------------------
#7. Write a program to calculate G.C.D or HCF of two numbers.
def hcf(n,m):
    hcfr=0
    h=0
    if(n>m):
        h=m
    else:
        h=n
    i=1
    while(i<=h):
        if( n%i==0 and m%i==0):
            hcfr=i
        i+=1
    return(hcfr)
'''n7= int(input(" q6 enter the 1st number :"))
m7=int(input(" q6 enter the second number:"))
print("the greatest comon diviser of th 2 number ",n7,"andm",m7,"is:",hcf(n7,m7))'''
#------------------------------------------------------------------------------------------------
#8 Write a program to calculate the LCM of two numbers. 
def lcm(n,m):
    lcmr=0
    h=0
    i=1
    h= n if(n<m) else m
    while(i<h):
        if(n%i==0 and m%i==0):
            lcmr=(n*m)//i
        print(i)
        i+=1
    return(lcmr)
'''n8= int(input(" q6 enter the 1st number :"))
m8=int(input(" q6 enter the second number:"))
print("the greatest comon diviser of th 2 number ",n8,"andm",m8,"is:",lcm(n8,m8))'''
#----------------------------------------------------------------------------------------
#9. Write a program to find the factorial of a number. 
'''n9=int(input("enter the number :"))
print("facrorial of the number ",n9, "is:",fact(n9))'''
#----------------------------------------------------------------------------------------

#10. Write a Program to calculate prime Factors of number.
# 22=2 11
def fnumber(n):
    for i  in range(2,n,1):
        while(n%i==0):
            print(i)
            n=n/i
    if(n>1):
      print(n)
'''n10=int(input("enter the number to find the prime factor of number:"))
print("the prime factor of the number is:")
fnumber(n10)'''
#----------------------------------------------------------------------------------
#11Write a program to check the given number is a palindrome or not. 
def palindrome(n):
    return "the number is palindrome" if revrese(n)==n else"not a palindrome"
'''n11=int(input("enter the number to chech palindrome or not:"))
print (palindrome(n11))'''
#-------------------------------------------------------------------------------------
#12. Write a Program to calculate prime Factors of number.
def prime(n):
    i=1
    count=0
    while(i<=n):
        if(n%i==0):
            count+=1
        i+=1
    return"prime"if(count==2) else "not a prime"
'''n=int(input("enter the number:"))
print("the entered number is a ",prime(n))'''
#------------------------------------------------------------------------------------------------
def fnumber(n):
    if(prime(n)=="prime"):
        print(n)
    else:
        for i  in range(2,n,1):
            if(n%i==0):
                if(prime(i)=='prime'):
                    print(i)
            
n10=int(input("enter the number to find the prime factor of number:"))
print("the prime factor of the number is:")
fnumber(n10)

