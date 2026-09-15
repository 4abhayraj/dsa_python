import array as arr

def find_pair(a,s):
    for i in range(0,len(a)):
        for j in range(0,len(a)):
            if a[i] + a[j] == s:
                print(f"pair is ({a[i]},{a[j]}) whose sum is {s}")
a=arr.array('i',[1,2,3,4,5,6,7,8])
s=5
find_pair(a,s)