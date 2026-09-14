import array as arr

ar=arr.array('i',[1,2,3,4,5,6,7,3,1])

odd=0
even=0
for i in ar:
    
    if i%2==0:
        even+=1
    elif i%2!=0:
        odd+=1 
    else:
        print ("error")
print(f"array is: {ar}")
print(f"nuber of odd in array is {odd} ")
print(f"number of even in arrat is {even}")