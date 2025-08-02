def cal(a,p):
    amount=a*p+a
    print(amount)
    print("the gst is:",a*p)

n=int(input("enter the amount:"))
if( n>5000):
    cal(n,0.18)
elif(n>=3000 and n<=4999):
    cal(n,0.07)
elif(n>=1000 and n<=2999):
    cal(n,0.05)
else:
    cal(n,0.03)