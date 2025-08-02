def count(n):
    c=0
    a=n
    while(n>0):
        n=n//10
        c+=1
    c1=c-1
    a=a%10**c1

    print(a)
n=int(input("enter the number: "))
count(n)

