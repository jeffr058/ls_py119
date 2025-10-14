# Problem 20
# Create a function that takes a list of numbers, all of which are the same except one. Find and return the number in the list that differs from all the rest.

# The list will always contain at least 3 numbers, and there will always be exactly one number that is different.
'''
input: list of numbers
output: unique number in list 
rules:
- all numbers will be the same except one
- list will have 3 or more numbers
- list will only have one unique number
- number can be float or integer

mental model:
In a list of numbers find the number that occurs once

data structures:
- dictionary of numbers and their counts

algorithm:
Create a dictionary of numbers and their counts
For each value in the dictionary
    If the value is 1
        Return the key
'''
def what_is_different(numbers):
        number_counts = {}
        for number in numbers:
            number_counts[number] = number_counts.get(number, 0) + 1
        
        for key, value in number_counts.items():
            if value == 1:
                return key

# Examples
print(what_is_different([0, 1, 0]) == 1)
print(what_is_different([7, 7, 7, 7.7, 7]) == 7.7)
print(what_is_different([1, 1, 1, 1, 1, 1, 1, 11, 1, 1, 1, 1]) == 11)
print(what_is_different([3, 4, 4, 4]) == 3)
print(what_is_different([4, 4, 4, 3]) == 3)