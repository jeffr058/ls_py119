# Create a function that takes two string arguments and returns the number of times that the second string occurs in the first string. Note that overlapping strings don't count: 'babab' contains 1 instance of 'bab', not 2.

# You may assume that the second argument is never an empty string.

'''
input: two strings
return: count of 2nd string occurring in 1st string
rules:
    - overlapping strings don't count
    - 2nd string is never empty

data structure:

algorithm:
    - Given string and substring
    - Determine how many times substring occurs in string
    - Return the count
'''
def count_substrings(string, substring):
    return string.count(substring)

# Examples
print(count_substrings('babab', 'bab') == 1)
print(count_substrings('babab', 'ba') == 2)
print(count_substrings('babab', 'b') == 3)
print(count_substrings('babab', 'x') == 0)
print(count_substrings('babab', 'x') == 0)
print(count_substrings('', 'x') == 0)
print(count_substrings('bbbaabbbbaab', 'baab') == 2)
print(count_substrings('bbbaabbbbaab', 'bbaab') == 2)
print(count_substrings('bbbaabbbbaabb', 'bbbaabb') == 1)
