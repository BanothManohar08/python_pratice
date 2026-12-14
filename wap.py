num=[10,15,2,3,9]
#num.reverse()
#print(num)
left=0
right=len(num)-1
while left<right:
    num[left],num[right]=num[right],num[left]
    left+=1
    right-=1
print(num)