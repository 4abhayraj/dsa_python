import array as ar

def find_mis_num_1_to_n(a):
    n=len(a)
    count=1
    for i in range(0,n):
        if count == a[i]:
            #print(count,"\t",a[i])
            count+=1
            continue
        else:
            print(f"missing num in the array is: {count}")
a=ar.array('i',[1,2,4])
find_mis_num_1_to_n(a)



