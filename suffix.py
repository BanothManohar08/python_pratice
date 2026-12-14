l1=[14,17,8,9,4,3,10]
n=len(l1)
suffix=[0]*n
suffix[n-1]=l1[n-1]
for i in range(n-2,-1,-1):
    suffix[i]=suffix[i+1]+l1[i]
print(suffix)
def query(left,right):
    if right==n-1:
        print(suffix[left])
        
    else:
        print(suffix[left]-suffix[right+1])

query(0,3)
query(0,6)
query(2,4)