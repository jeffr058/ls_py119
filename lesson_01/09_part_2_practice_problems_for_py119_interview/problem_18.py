# Problem 18
# Create a function that takes a list of integers as an argument. Determine and return the index N for which all numbers with an index less than N sum to the same value as the numbers with an index greater than N. If there is no index that would make this happen, return -1.

# If you are given a list with multiple answers, return the index with the smallest value.

# The sum of the numbers to the left of index 0 is 0. Likewise, the sum of the numbers to the right of the last element is 0.
'''
input: list of integers
output: integer as idx n OR -1
rules:
- idx n is not included in either sum
- if no eligible idx, return -1
- sum of left of idx 0 is 0
- sum of right of last idx is 0
- if multiple eligible indexes, return smallest idx

data structures: 
- lists (slices)

algorithm:
For each idx in the range of length of list
    Have two groups of sums, one on either side of the current idx 
    * group1 [:idx], group2 [idx + 1:]
    If the groups are equal
        Return the idx
    If not
        Repeat process with the next idx as current idx
If no groups are equal, return -1
'''
def equal_sum_index(nums):
    for n in range(len(nums)):
        left_of_n_total = sum(nums[:n])
        right_of_n_total = sum(nums[n + 1:])
        if left_of_n_total == right_of_n_total:
            return n
    
    return -1

equal_sum_index([1, 2, 4, 4, 2, 3, 2])

# Examples
print(equal_sum_index([1, 2, 4, 4, 2, 3, 2]) == 3)
print(equal_sum_index([7, 99, 51, -48, 0, 4]) == 1)
print(equal_sum_index([17, 20, 5, -60, 10, 25]) == 0)
print(equal_sum_index([0, 2, 4, 4, 2, 3, 2]) == -1)

# The following test case could return 0 or 3. Since we're
# supposed to return the smallest correct index, the correct
# return value is 0.
print(equal_sum_index([0, 20, 10, -60, 5, 25]) == 0)