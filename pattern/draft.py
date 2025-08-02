def q1(n,key):
    a=[]
    for i in range(n):
        a.append(i+1)
    print(a)
    h=len(a)-1
    l=0
    mid=(l+h)//2
    print(len(a))
    i=0
    while(l<=h): 
        i+=1
        mid=(l+h)//2
        if(a[mid]==key):
            return mid
        elif(a[mid]<key):
            l=mid+1
        elif(a[mid]>key):
            h=mid-1   
    print("not there ") 
n=10
key=12
q1(n,key)