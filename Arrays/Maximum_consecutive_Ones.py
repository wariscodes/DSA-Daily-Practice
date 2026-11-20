# Q. Find the Maximum Consecutive Ones in Given array??

arr = [1 , 0 , 1, 1, 1, 0 , 1, 1, 0 , 0 ,1, 1,1 ,1 ,1 , 0 ,1]
count = 0

max_count = 0

for i in range(0 , len(arr)):
    if arr[i] == 1:
        count += 1
    else:
        max_count = max(max_count , count)
        count = 0
        
print(max(max_count , count))

# Time Complexity = O(n)
# Space Complexity = O(1)