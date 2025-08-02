#66. Write a program to Calculate Reverse a number using Recursion. 
def reverse(n,r):
    if (n==0):
        return r
    a=reverse(n//10,(n%10)+r*10)
    print(a)
    return a
n=int(input("enter the number :"))
print("reverse of number is :",reverse(n,0))