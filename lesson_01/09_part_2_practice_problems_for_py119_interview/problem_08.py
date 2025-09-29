'''
input: string of lowercase alpha chars
return: length of longest vowel substring

data structure: possibly list

algorithm: 
- Given string
- Determine the longest vowel substring
* Set storage to empty list
* Set length to 0
* For char in string
    * If char not vowel
        * Add length to storage
        * Set length to 0
    * If char is vowel
        * Add 1 to length 
* Get longest length value in storage
- Return the longest length
'''
def longest_vowel_substring(string):
    storage = []
    length = 0

    for char in string:
        if char not in 'aeiou':
            storage.append(length)
            length = 0
        else:
            length += 1
    
    storage.append(length)
    return max(storage)

print(longest_vowel_substring('sequoias')) 
# [0, 1, 4, 0]


# Examples
# print(longest_vowel_substring('cwm') == 0)
# print(longest_vowel_substring('many') == 1)
# print(longest_vowel_substring('launchschoolstudents') == 2)
# print(longest_vowel_substring('eau') == 3)
# print(longest_vowel_substring('beauteous') == 3)
# print(longest_vowel_substring('sequoia') == 4)
# print(longest_vowel_substring('miaoued') == 5)