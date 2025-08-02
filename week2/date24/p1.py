n=int(input("enter the number of elements in the list:"))
v=[]
for i in range(1,n+1):
    #a=int(input())
    v.append(i)
print('value before=',*v)
l=len(v)
print("sum o fthenumber",sum(v))
#for i in range(l):
# v[i]=0 if((v[i])%2==0)else 1 
print('value after =',*v)
print(v)
p=1
for i in range(len(v)):
    p=v[i]*p
print("product o the ",v,"=",p)
#t=(True,'1',2)
