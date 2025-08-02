'''n=[10,4,8,3]
n1=[]
n2=[0]
sum=0
o=[]
sum2=0
for i in range(len(n)):
    n1.append(0)if(i==0) else n1.append(sum)
    sum=n[i]+sum
print(n1)
for i in range(len(n)-1,0,-1):
    sum2=sum2+n[i]
    n2.append(sum2)
print(n2[::-1])
n2[::]=n2[::-1]
for i in range(len(n)):
    s=abs(n1[i]-n2[i])
    
    o.append(s)
print(o)'''
def q1(a,key):
    '''a=[]
    for i in range(n):
        a.append(i+1)
    print(a)'''
    h=len(a)-1
    l=0
    mid=(l+h)//2
    print(len(a))
    i=0
    while(l<=h):
        print('run',i)  
        i+=1
        mid=(l+h)//2
        if(a[mid]==key):
            print(mid,a[mid])
            return mid
        elif(a[mid]<key):
            l=mid+1
            #h=h
        elif(a[mid]>key):
            #l=l
            h=mid-1   
    print("not there ") 
n=int(input("input enter the number:"))
a=list(map(int,input().split()))
key=int(input("enter the key :"))
q1(a,key)
'''x=input("enter the numbers :")
n=x.split(x)
y=map(int,x)
print(list(y))
res=map(int,input().split())
print(res)'''