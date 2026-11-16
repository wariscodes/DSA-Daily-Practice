# Find the missing number in given array????

# APPROCH 1(BRUTE FORCE)
arr = [0 , 1 , 3 , 4]

for i in range(0 , len(arr) + 1):
    if i not in arr:
        print("Missing number is :",i)
        
# TIME COMPLEXITY = O(n ** 2)
# SPACE COMPLEXITY = O(1)
        
# APPROCH 2(OPTIMAL)
arr = [0 , 1 , 3 , 4]
n = len(arr)

expected_sum = n * (n + 1) // 2
actual_sum = sum(arr)

print("Missing number is :",expected_sum - actual_sum)

# TIME COMPLEXITY = O(n)
# SPACE COMPLEXITY = O(1)
