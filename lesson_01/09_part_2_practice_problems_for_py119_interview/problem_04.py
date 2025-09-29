'''
input: list of integers
output: RETURN tuple of two numbers closest together in value
rules:
    - if multiple pairs are equally close, return pair occuring first in list
    
data structure: tuple, possibly list?

For each integer in the list
    Get diff with every integer of rest of list
    Start w/ stored value to be diff of first int and second int
    Check if each diff is less than the stored value
        If it is
            Reassign stored value to current diff value
            Assign pair tuple with integer and current integer
Return pair
'''
def closest_numbers(lst):
    stored_value = abs(lst[0] - lst[1])
    pair = (lst[0], lst[1])

    for idx, integer in enumerate(lst):
        for num in lst[idx + 1:]:
            difference = abs(integer - num)
            if difference < stored_value:
                stored_value = difference
                pair = (integer, num)
    return pair
            
# Examples
print(closest_numbers([5, 25, 15, 11, 20]) == (15, 11))
print(closest_numbers([19, 25, 32, 4, 27, 16]) == (25, 27))
print(closest_numbers([12, 22, 7, 17]) == (12, 7))