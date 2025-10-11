# Problem 12
# Create a function that takes a string as an argument and returns True if the string is a pangram, False if it is not.

# Pangrams are sentences that contain every letter of the alphabet at least once. For example, the sentence "Five quacking zephyrs jolt my wax bed." is a pangram since it uses every letter at least once. Note that case is irrelevant.
'''
input: string
output: Boolean
rules:
- return True if string contains all letters of alphabet, otherwise False
- case insensitive

data structure:
- list of chars in string
- set of unique chars in string

algorithm:
For each char in string
    If char not in alphabet
        return False
Return True
'''
def is_pangram(string):
    alpha_chars = [char.lower() for char in string if char.isalpha()]
    return set(alpha_chars) == set('abcdefghijklmnopqrstuvwxyz')

# Examples
print(is_pangram('The quick, brown fox jumps over the lazy dog!') == True)
print(is_pangram('The slow, brown fox jumps over the lazy dog!') == False)
print(is_pangram("A wizard's job is to vex chumps quickly in fog.") == True)
print(is_pangram("A wizard's task is to vex chumps quickly in fog.") == False)
print(is_pangram("A wizard's job is to vex chumps quickly in golf.") == True)

my_str = 'Sixty zippers were quickly picked from the woven jute bag.'
print(is_pangram(my_str) == True)