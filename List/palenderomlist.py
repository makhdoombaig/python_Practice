def ispallendrom(num):
    i,j = 0,len(num)-1
    while i < j:
        if num[i]!= num[j]:
            return False
        i +=1
        j -=1

    return True

print(ispallendrom([1,2,5,2,1]))