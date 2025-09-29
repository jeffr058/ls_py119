'''
input: list of integers
return: num of identical pairs of integers
rules:
    - if list empty or has one integer, return 0
    - if an integer occurs more than twice, only count the pairs
summary: 
    - Given list of numbers, count the number of matching pairs. Fewer than two numbers in the list should return 0. Only exact pairs count.

data structure: ?

algorithm:
- Given numbers
* Set dictionary to empty dictionary
- For each number
    - Determine if number occurs more than once
    - If number not in dictionary, add as key to dictionary and add 1 to value

- For each key
    - If count is odd
        - Reassign value by subtracting 1
    - Divide by 2 to get num_of_pairs

- Sum the values of dictionary
- Return result
'''
def pairs(numbers):
    dictionary = {}

    for number in numbers:
        if numbers.count(number) > 1:
            dictionary[number] = dictionary.get(number, 0) + 1
    
    for key, value in dictionary.items():
        if value % 2 == 1:
            dictionary[key] = value - 1
        dictionary[key] = value // 2

    return sum(dictionary.values())

# pairs([3, 1, 4, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7])
# Examples
print(pairs([3, 1, 4, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7]) == 3)
print(pairs([2, 7, 1, 8, 2, 8, 1, 8, 2, 8, 4]) == 4)
print(pairs([]) == 0)
print(pairs([23]) == 0)
print(pairs([997, 997]) == 1)
print(pairs([32, 32, 32]) == 1)
print(pairs([7, 7, 7, 7, 7, 7, 7]) == 3)