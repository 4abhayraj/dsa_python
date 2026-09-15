import array as arr

ar=arr.array('i',[1,22,3,4,5,6,7])
r=arr.array('i',[])
#print(ar[0])
for i in range(len(ar)-1,0-1,-1):
    r.append(ar[i])
print(f"Reversed arrayy is : {r}")
    