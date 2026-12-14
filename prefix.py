l1=[14,17,8,9,4,3,10]
n=len(l1)
prefix=[0]*n
prefix[0]=l1[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+l1[i]
    print(prefix[i],end=" ")
def query(left,right):
    if left==0:
        print(prefix[right])
        
    else:
        print(prefix[right]-prefix[left-1])

    query(0,3)
    query(0,6)
    query(2,4)