import array as arr

array1=arr.array('i',[10,20,30,40,50])

sum=0
avg=0
for i in range(0,len(array1)):
    sum+=array1[i]

print(f"Average of the array: {sum/len(array1)} ")

print(f"sum of the array is: {sum}")