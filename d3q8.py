def q8(n,m):
    a=m
    countn=0
    countm=0
    b=n
    while(m>0):
        m=m//10
        countm+=1
    print("m=",countm)
    while(n>0):
        n=n//10
        countn+=1
    print("count n",countn)
    print(b%10**(countn-countm))
    print(a%10**(countm)*10**(countn-countm))
    o=a%10**(countm)*10**(countn-countm)+(b%10**(countn-countm))
    print(o)

q8(1234567,567)
