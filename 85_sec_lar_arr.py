import array as arr

ar=arr.array('i',[100,2,3,4,5,45,32,222,33,11,44,55])
print(f"Array : {ar}")
max=0
for i in range(0,len(ar)):
    
    if ar[i] > max :
        max = ar[i]

print (f"Maximum no. in array is : {max}")

#removing first largest no. from array

ar.remove(max)

sec_lar=0

for j in range(0,len(ar)):
    if ar[j] > sec_lar:
        sec_lar = ar[j]
print(f"second largest in the array is : {sec_lar}")