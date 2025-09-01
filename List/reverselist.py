def reverselist (nums):
    i,j = 0,len(nums)-1
    while i < j :
        nums[i],nums[j] = nums[j],nums[i]
        i +=1
        j-=1
    return nums

print(reverselist([1,5,8,9,50,2,5,4]))