# Problem 19
# Create a function that takes a list of integers as an argument and returns the integer that appears an odd number of times. There will always be exactly one such integer in the input list.
'''
input: list of integers
output: integer whose frequency in list is odd
rules:
- there will be only one in the list
- 0 counts as valid return value

mental model:
- In a list of integers, determine which one occurs an odd number of times; the other integers will occur an even number of times.

data structures:
- dictionary of integers and their counts
- set of unique integers

algorithm:
Create a dictionary of integer counts
For each value in dictionary
    If the value is odd
        Return key (integer)
'''
def odd_fellow(nums):
    num_counts = {}
    for num in nums:
        num_counts[num] = num_counts.get(num, 0) + 1
    
    for key, value in num_counts.items():
        if value % 2 == 1:
            return key

# Examples
print(odd_fellow([4]) == 4)
print(odd_fellow([7, 99, 7, 51, 99]) == 51)
print(odd_fellow([7, 99, 7, 51, 99, 7, 51]) == 7)
print(odd_fellow([25, 10, -6, 10, 25, 10, -6, 10, -6]) == -6)
print(odd_fellow([0, 0, 0]) == 0)