'''
input: string
return: dict whose keys are lowercase chars, values are count of occurrences
rules:
    - non-lowercase alpha chars are ignored
    - empty string results in empty dict
    - non alpha chars result in empty dict
    - chars are in dictionary in order of chars in string

summary: 
    - Given a string, go through the chars and store the lowercase letters and the count of their occurrence in the string. Create a dictionary where the letters are the key and their counts are the values.

data structure: list?

algorithm:
- For each unique lowercase char
* If char is lowercase and not in storage
    * Add to storage
* For char in storage
    - Add as key to dictionary with value being count of char in string
'''
def count_letters(string):
    storage = [
        char 
        for char in string 
        if char.isalpha() 
        if char == char.lower()
    ]
    
    return {
        char: string.count(char)
        for char in storage
    }

# Examples
expected = {'w': 1, 'o': 2, 'e': 3, 'b': 1, 'g': 1, 'n': 1}
print(count_letters('woebegone') == expected)

expected = {'l': 1, 'o': 1, 'w': 1, 'e': 4, 'r': 2,
            'c': 2, 'a': 2, 's': 2, 'u': 1, 'p': 2}
print(count_letters('lowercase/uppercase') == expected)

expected = {'u': 1, 'o': 1, 'i': 1, 's': 1}
print(count_letters('W. E. B. Du Bois') == expected)

print(count_letters('x') == {'x': 1})
print(count_letters('') == {})
print(count_letters('!!!') == {})