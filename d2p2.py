number=int(input("enter the number of even and odd numbers to print:"))
n=1
i=1
m=number
sum=0
sumo=0
for j in range(1,(m*2)+1,2):
    print(j)
    sumo=sumo+j
print("sum of ",number," odd numbers",sumo)
while(n<=number):
    if(i%2==0):
        print(i)
        sum=sum+i
        n+=1
    i+=1
print("sum of ",number," even number:",sum)


