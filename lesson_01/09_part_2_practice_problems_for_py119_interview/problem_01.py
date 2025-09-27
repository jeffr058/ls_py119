'''
input: list of nums
output: return a new list
rules:
    - for each num
        - get count of how many nums in list are smaller than it
            if any of smaller nums occur multiple times, only count once
        - place answer in a new list
    - return the new list

data structure: list, set

algorithm:
- Given nums
- Set unique_nums to nums converted to set and back to list
- For num in nums 
    - Set count = 0
    - For each unique_num in unique_nums
        - If num > unique_num    
            - Add 1 to count
    - Add count to result
- Return result

Then convert working code to list comprehension
'''
def smaller_numbers_than_current(nums):
    unique_nums = list(set(nums))
    result = []

    return [
        sum([1 for unique_num in unique_nums 
               if num > unique_num]) 
        for num in nums]

# Examples
print(smaller_numbers_than_current([8, 1, 2, 2, 3]) == [3, 0, 1, 1, 2])
print(smaller_numbers_than_current([7, 7, 7, 7]) == [0, 0, 0, 0])
print(smaller_numbers_than_current([6, 5, 4, 8]) == [2, 1, 0, 3])
print(smaller_numbers_than_current([1]) == [0])

my_list = [1, 4, 6, 8, 13, 2, 4, 5, 4]
result   = [0, 2, 4, 5, 6, 1, 2, 3, 2]
print(smaller_numbers_than_current(my_list) == result)