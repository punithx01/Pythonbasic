def length(n):
    count=0
    while(n>0):
        n=n//10
        count+=1
    print("the length of the digits is :",count)
    return count
def reverse(n):
  i=1
  while(length(n)>0):
    n=n//10*i
    a=n
    b=0
    if(a>=b):
      b=a
    print(b)
    i+=1
reverse(12745)
