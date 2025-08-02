from collections import defaultdict
mat=[[1,2,3],[4,5,6],[7,8,9]]
ans=[[0]*len(mat[0])]*len(mat)

for i in range(len(mat)):
    for j in range(len(mat[i])):
        ans[i][j]=mat[j][i]
print(ans)
'''a=[1,2,3,4,5,6,7,8,9,10]
b=[]
b.append(a)
#a.append(mat[:1:])
print(b)'''
'''a=[i for i in range(1,10,1)]
print(a)
b=[print(list.count(i)) for i in a]'''
stud={'name':'xyz','num':'2','marks':int}
a=stud.get('name')
#stud['marks'].append(25)
#stud['marks'].append(2)
#print(stud['marks'])
a=defaultdict(list)
stud['marks']+=1

