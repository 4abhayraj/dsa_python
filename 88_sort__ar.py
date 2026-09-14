import array as arr

def sort_array(a):
    n=len(a)

    for i in range(0,n):
        for j in range(0,n-1-i):
            if a[j] > a[j+1]:
                a[j],a[j+1] = a[j+1],a[j]
a=arr.array('i',[1,22,33,44,32,12,24,11])
sort_array(a)
print(a)
