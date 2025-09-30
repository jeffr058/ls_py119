'''
input: string (s)
return: tuple of string (t) and integer (k)
rules:
    - s == t * k
    - t: shortest possible substring
    - k: largest possible repeat count

data structure: 

algorithm:
- for each index in string
    - get count of range (index, index + 1)
    - multiply count by range
    - if result equals string
        - return result
'''
def repeated_substring(s):
    for index in range(len(s)):
        end = index + 1
        t = s[:end]
        k = s.count(s[:end])
        if s == t * k:
            return (t, k)

# repeated_substring('xyzxyzxyz')

# Examples
print(repeated_substring('xyzxyzxyz') == ('xyz', 3))
print(repeated_substring('xyxy') == ('xy', 2))
print(repeated_substring('xyz') == ('xyz', 1))
print(repeated_substring('aaaaaaaa') == ('a', 8))
print(repeated_substring('superduper') == ('superduper', 1))