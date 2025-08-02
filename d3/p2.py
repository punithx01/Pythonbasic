
def rev2(n):
    n1=n
    a=0
    rev=0
    while(n>0):
        a=n%10
        rev=rev*10+a
        n//=10
    print(rev)
    a=0
    o=0
    rev1=0
    while (rev>0):
        a=rev%100
        #print(a)
        if(a<10):
            o=o*10+a
        else:
            o=o*100+a
        #print(rev1)
        rev//=100
    print(o)
rev2(1010201040)
