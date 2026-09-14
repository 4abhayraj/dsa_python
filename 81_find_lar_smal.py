import array as ar

arr=ar.array('i',[10,20,99,1,30,40,50,5,90])
print(arr)
largest=0
g=1 #ptr for greatest
smallest=99999
s=1 #ptr for smallest

for i in range(0,len(arr)):
    if arr[i] > arr[g] and largest < arr[i]:
        largest= arr[i]
        g+=1
for j in arr:
    if j<smallest:
        smallest=j
        

print(f"the largest in array is {largest}")
print(f"the smallest in the array is {smallest}")