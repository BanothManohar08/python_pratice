nums=[-2,1,-3,4,-1,2,1,-5,4]
n=len(nums)
max_sum=float('-inf')
sum=0
for i in range(n):
    sum+=nums[i]
    max_sum=max(max_sum,sum)
    if sum<0:
        sum=0
print(max_sum)