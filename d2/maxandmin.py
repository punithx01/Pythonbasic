def max(n):
    neg = n < 0  
    n = abs(n) 
    a=n
    mdigit = 0 
    while n > 0:
        digit = n % 10
        if digit > mdigit:
            mdigit = digit
        n //= 10
    return -min(a) if neg else mdigit  
def min(n):
    neg =n<0
    n=abs(n)
    a=n
    mindigit=9
    while n>0:
        digit=n%10
        if(digit<mindigit):
            mindigit=digit
        n//=10
    return -max(a) if neg else mindigit
n=int(input("enter tye number :"))
print("maximu is :",max(n))
print("minimum is :",min(n))

