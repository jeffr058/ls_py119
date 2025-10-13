# Create a function that takes two strings as arguments and returns True if some portion of the characters in the first string can be rearranged to match the characters in the second. Otherwise, the function should return False.

# You may assume that both string arguments only contain lowercase alphabetic characters. Neither string will be empty.
'''
input: two strings
output: Boolean
rules:
- return True if chars in string1 can be rearranged to match string2
- otherwise return False

mental model: there must be at least the same number of the same chars in string1 as are in string2

data structures:
- dictionary with char counts 
- set with string2 chars

algorithm:
Create a mapping of unique chars and their counts from string1
Create the same mapping for string2
For keys in string2 dictionary
    Check if their values are less than the values in string1 dictionary

'''
def get_char_counts(string):
    char_counts = {}
    for char in string:
        char_counts[char] = char_counts.get(char, 0) + 1
    
    return char_counts

def unscramble(string1, string2):
    string1_char_counts = get_char_counts(string1)
    string2_char_counts = get_char_counts(string2)

    for key, value in string2_char_counts.items():
        if key not in string1_char_counts or value > string1_char_counts[key]:
            return False
    return True

# Examples
print(unscramble('ansucchlohlo', 'launchschool') == True)
print(unscramble('phyarunstole', 'pythonrules') == True)
print(unscramble('phyarunstola', 'pythonrules') == False)
print(unscramble('boldface', 'coal') == True)
print(unscramble('olc', 'cool') == False)