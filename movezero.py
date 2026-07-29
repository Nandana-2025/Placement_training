nums=[1,2,0,3,0,4,5,]
for i in range(nums):
    if nums[i]==0:
        del 0
        nums.append(0)
    else:
        print("No zeros")    