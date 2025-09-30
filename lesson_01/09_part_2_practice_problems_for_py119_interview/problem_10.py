# Create a function that takes a string of digits as an argument and returns the number of even-numbered substrings that can be formed. For example, in the case of '1432', the even-numbered substrings are '14', '1432', '4', '432', '32', and '2', for a total of 6 substrings.

# If a substring occurs more than once, you should count each occurrence as a separate substring.

'''
input: string of digits
return: number of possible even-numbered substrings
rules:
    - substrings that occur more than once will each count as 1

data structure: possibly list

algorithm:
- For each digit in string
    - Get every substring in string starting from digit to end of string
        - If substring is even numbered, add 1 to count
- Return count
'''
def even_substrings(string):
    total = 0
    for index in range(len(string)):
        end = index
        for _ in range(len(string[index:])):
            end += 1
            substring = string[index:end]
            if int(substring) % 2 == 0:
                total += 1
    return total

# Examples
print(even_substrings('1432') == 6)
print(even_substrings('3145926') == 16)
print(even_substrings('2718281') == 16)
print(even_substrings('13579') == 0)
print(even_substrings('143232') == 12)