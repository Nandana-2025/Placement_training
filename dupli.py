nums=[1,2,3,1,2,123,1,1,2,3]
list=set()
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]==nums[j]:
            list.add(nums[i])
print(list)          