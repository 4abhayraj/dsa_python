import array as arr

def rotate_ar(a,k):
    n=len(a)

    k=k%n

    a=a[k:] + a[:k]

    print(a)
a=arr.array('i',[1,2,3,4,5,6,7,8])
k=2
rotate_ar(a,k)

