s ="cbaebabacd"
p="abc"
ls=len(s)
lp=len(p)
fs=26*[0]
fp=26*[0]
for i in range(lp):
    fp[ord(p[i])-ord('a')]+=1
    fs[ord(s[i])-ord('a')]+=1
arr=[]
if(fp==fs):
    arr.append(0)
for i in range(lp,ls):
    print("in",i)
    print("s:",s[i-lp])
    fs[ord(s[i-lp])-ord('a')]-=1
    fs[ord(s[i])-ord('a')]+=1
    if(fp==fs):
        print("i:",i)
        arr.append(i-lp+1)
print(arr)
