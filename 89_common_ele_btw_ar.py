#find common ele btw two array

import array as arr

def common_ele(a,b,c):
    n=len(a)
    m=len(b)
    for i in range(n):
        for j in range(0+i,m):
            
            if a[i]==b[j] | a[i] not in c:
                c.append(a[i])

    print(c)
    return c
a=arr.array('i',[1,2,3,4,3,2,1,1,2,3])
b=arr.array('i',[1,3,2,1,3,22,11])
c=arr.array('i',[])
common_ele(a,b,c)
