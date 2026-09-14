import array as arr

def mer_2_arr_rev_dup(a,b):
    c=arr.array('i',[])

    for i in range(0,len(a)):
        for j in range(0,len(b)):
            if (a[i] not in c):
                c.append(a[i])
            elif b[j] not in c:
                c.append(b[j])
    print(c)
    return c

a=arr.array('i',[1,2,3,4,5,5,7,8,66,1])
b=arr.array('i',[4,5,6,7,8])

mer_2_arr_rev_dup(a,b)
