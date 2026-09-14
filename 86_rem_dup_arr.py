import array as ar

a=ar.array('i',[1,2,3,4,5,4,4,66,77,8,5])
new_arr=ar.array('i',[])
print(f"array is : {a}")
dup=ar.array('i',[])
#remove dupliucate array

for i in range(0, len(a)):
    for j in range(0,len(a)):
        if j == i :
            continue
        if a[j]==a[i]:
            duplicate=j
            if a[j] in dup:
                continue
            else:
                dup.append(a[duplicate])
for k in range(0,len(a)):
    if a[k] not in dup:
        new_arr.append(a[k])
new_arr=dup+new_arr
new_arr=sorted(new_arr)
print(f"duplicate ellements are : {dup}")
print(f"new array with removed duplicates are is: {new_arr}")