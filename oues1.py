l=[2,7,11,15]
t=9
for i in range(len(l)):
    for j in range(i+1,len(l)):
        if l[i]+l[j]==t:
            print([i,j])
k=[3,2,4]
d=6            
for i in range(len(k)):
    for j in range(i+1,len(k)):
        if k[i]+k[j]==d:
            print([i,j])
