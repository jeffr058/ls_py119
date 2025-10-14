# Problem 16
# Create a function that returns the count of distinct case-insensitive alphabetic characters and numeric digits that occur more than once in the input string. You may assume that the input string contains only alphanumeric characters.
'''
input: string
output: int as count of unique alnum chars that occur more than once
rules:
- case insensitive count
mental model:
- for each char that occurs 2 or more times, add 1 to count

data structures:
- set of unique chars
- dictionary of chars and their counts
- list of chars

algorithm:
Create a set of chars in string
For each char in set
    Add char and tally count to char counts dict
For value in char counts dict
    If value is > 1
        Add 1 to count
Return the count
'''
def distinct_multiples(string):
    char_counts = {}

    for char in string.lower():
        char_counts[char] = char_counts.get(char, 0) + 1
    
    return len(
        [
            value 
            for value in char_counts.values() 
            if value > 1
        ]
    )
# Examples
print(distinct_multiples('xyz') == 0)               # (none)
print(distinct_multiples('xxyypzzr') == 3)          # x, y, z
print(distinct_multiples('xXyYpzZr') == 3)          # x, y, z
print(distinct_multiples('unununium') == 2)         # u, n
print(distinct_multiples('multiplicity') == 3)      # l, t, i
print(distinct_multiples('7657') == 1)              # 7
print(distinct_multiples('3141592653589793') == 4)  # 3, 1, 5, 9
print(distinct_multiples('2718281828459045') == 5)  # 2, 1, 8, 4, 5