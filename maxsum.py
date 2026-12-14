nums=[-2,1,-3,4,-1,2,1,-5,4]
n=len(nums)
max_sum=nums[0]
for i in range(n):
    for j in range(i,n):
        current_sum=sum(nums[i:j+1])
        max_sum=max(max_sum,current_sum)
print(max_sum)