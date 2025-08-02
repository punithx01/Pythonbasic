def q1(n):
    a=0
    sum=0
    while(n>0):
        a=n%10
        n=n//10
        sum=sum+a
    if(sum>=9):
        print(sum)
        
    return  q1(sum) if sum>=9 else sum
def q2(n):
    n1=n
    a=0
    c1=n
    co=0
    o=0
    nm=0
    if(n<0):
        n=-1*n
        c1=n
        nm=1
        n1=n
    while(c1>0):
        c1=c1//10
        co+=1
        print(co)
    co=co-1
    i=0
    while(i<co):
        #print(" it is is start in while",i,"=",o)
        a=n%10
        #print(n%10)
        if(a%2==0):
            o=o+1*10**i
            #print("it is in if of stage ",i,"=",o)
        else:
            o=o+0*10**i
            #print("in else",i,"=",o)
        #print("in while",i,"=",o)
        i+=1
        n//=10
    if(nm):
        print("final output of ",n1,"=",-1*o)
    else:    
        print("final output of ",n1,"=",o)
#q2(1124352)
def rev(n):
    a=0
    rev1=0
    nm=0
    if(n<0):
        n=n*-1
        nm=1
    while(n>0):
        a=n%100
        n//=100
        rev1=rev1*10+a
    return rev1*-1 if(nm) else rev1

#print(rev(-123456))
def min1(n):
    a=n
    nm=0
    if(n<0):
        n=n*-1
        a=n
        nm=-1
    min1=9
    while(n>0):
        b=n%10
        print(b)
        if(b<min1):
            min1=b
        n=n//10
    return (max(a))*nm if nm else min1
def max(n):
    a=0
    nm=0
    if(n<0):
        n=n*-1
        a=n
        nm=-1
    max1=0
    while(n>0):
        a=n%10
        if(a>max1):
            max1=a
        n//=10
    return min1(a)*nm if nm else max1
n=int(input("enter the number:"))
print("the maximum number of ",n,"is",max(n))
def min(n):
    a=n
    nm=0
    if(n<0):
        n=n*-1
        a=n
        nm=-1
    min1=9
    while(n>0):
        b=n%10
        print(b)
        if(b<min1):
            min1=b
        n=n//10
    return (max(a))*nm if nm else min1
#
# n=int(input("enter the number:"))
#print("the minimum number is ",n,"is",min(n))



