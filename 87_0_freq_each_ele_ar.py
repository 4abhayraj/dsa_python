import array as arr

a=arr.array('i',[1,2,3,4,5,6,6,6,5])
count=0
for i in range(0,len(a)):
    print(f"frequency of {a[i]} is : {k}")
    if a[i] in a:
        count+=1

print("\n ",count)
