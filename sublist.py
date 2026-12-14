nums=[2,1,5,3,4]
sublist=[] 
for i in range(len(nums)):
    for j in range(i, len(nums)):
        sublist.append(nums[i:j+1])
print(sublist)
