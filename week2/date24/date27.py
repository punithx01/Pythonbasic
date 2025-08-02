'''n=[1,2,3,4,5,6]
i=0
j=len(n)-1
print(n)
while(i<j):
    a=n[i]
    n[i]=n[j]
    n[j]=a
    i+=1
    j-=1
print(n)
for i in range(0,len(n)-1,2):
    a=n[i]
    n[i]=n[i+1]
    n[i+1]=a
print(n)'''
#selection sort
'''def ssort(a):
    l=len(a)
    for i in range(0,l,1):
        for j in range(i+1,l,1):
            if(a[i]>a[j]):
                a[i],a[j]=a[j],a[i]
a=[23,12,67,98,76,2,98]
print(a)
ssort(a)
print(a)'''
'''def revssort(a):
    l=len(a)

    for i in range(1,0,-1):
        for j in range(i-1,-1,-1):
            if(a[i]<a[j]):
                a[i],a[j]=a[j],a[i]
a=[23,12,67,98,76,2,98]
print("in rev:")
revssort(a)
print(a)'''
def userssort(a,n):
    l=len(a)
    for i in range(n-1,l-1,1):
        for j in range(i,l,1):
            if(a[i]<a[j]):
                a[i],a[j]=a[j],a[i]
            #else:
                #a[i-1],a[j]=a[j],a[i-1]
#a=[90,65,32,97,122,48,57]
#print(a)
#print("in rev:")
#userssort(a,3)
#print(a)
def bsort(a):
    l=len(a)
    for i in range(0,len(a),1):
        for j in range(0,len(a)-1-i,1):
            if(a[j]>a[j+1]):
                a[j],a[j+1]=a[j+1],a[j]
#a=[90,65,32,97,122,48,57]
#bsort(a)
#print(a)
def nbsort(a):
    l=len(a)
    for i in range(len(a),-1,-1):
        for j in range(len(a)-1,i-1,-1):
            if(a[j-1]>a[j]):
                a[j],a[j-1]=a[j-1],a[j]
#a=[90,65,32,97,122,48,57]
#nbsort(a)
#print(a)
#
'''def q1(a):
    k=a[len(a)-1]
    for i in range(len(a)):
        #print(i,a)
        if(a[i]>k):
            for j in range(i,len(a)):
                if(a[j]<a[i]):
                    a[i],a[j]=a[j],a[i]         
a=[7,18,7,45,33,18,1,17,7]
q1(a)
print(a)'''
def q2(n):
    a=len(n)-1
    d=[]*a
    f=[]*a
    j=0

    while(j<a):
        i=0
        while(i<a):
            if(n[i]==n[j]):
                f[i]+=1
                break
            i+=1
        if (i==c



n3=[7,18,7,45,33,18,1,17,7]
q2(n3)