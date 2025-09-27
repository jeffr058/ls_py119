'''
input: list of integers
output: RETURN lowest sum of 5 consecutive nums in list
rules:
    - if list contains < 5 elements, return None

data structure: list?

algorithm:
- Given lst of integers
- If lst contains < 5 integers, return None
- Determine which 5 consecutive integers retuns the smallest sum
- Set sum_ to empty list
    - For each index of length of lst
        - If the length of slice starting at index 0 is equal to 5
            - Get the sum of integers at index thru index + 5
            - Add the sum to sum_
- Return the minimum sum_

Then convert for loop into list comprehension
'''
def minimum_sum(lst):
    if len(lst) < 5:
        return None
    
    sum_ = [
        sum(lst[idx:idx + 5])
        for idx in range(len(lst))
        if len(lst[idx:idx + 5]) == 5
    ]
    
    return min(sum_)

print(minimum_sum([1, 2, 3, 4, 5, -5]))

# Examples
print(minimum_sum([1, 2, 3, 4]) is None)
print(minimum_sum([1, 2, 3, 4, 5, -5]) == 9)
print(minimum_sum([1, 2, 3, 4, 5, 6]) == 15)
print(minimum_sum([55, 2, 6, 5, 1, 2, 9, 3, 5, 100]) == 16)
print(minimum_sum([-1, -5, -3, 0, -1, 2, -4]) == -10)