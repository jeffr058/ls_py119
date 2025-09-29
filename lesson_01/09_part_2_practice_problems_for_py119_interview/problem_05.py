'''
input: string
return: most occurring char in string
rules:
    - if multiple chars w/ same greatest frequency, return the char appearing first
    - case insensitive

data structure: maybe list or dictionary

algorithm:
- Given string
- For each unique char as lowercase in string
    - Get count of char in string
    - Store char and count
- Return first appearing char with highest count
'''
def most_common_char(string):
    lowercase_string = string.lower()
    dictionary = {char: lowercase_string.count(char) 
                  for char in lowercase_string}

    def by_count(item):
        return item[1]
    
    return max(dictionary.items(), key=by_count)[0]

# print(most_common_char('Hello World'))
# Examples
print(most_common_char('Hello World') == 'l')
print(most_common_char('Mississippi') == 'i')
print(most_common_char('Happy birthday!') == 'h')
print(most_common_char('aaaaaAAAA') == 'a')

my_str = 'Peter Piper picked a peck of pickled peppers.'
print(most_common_char(my_str) == 'p')

my_str = 'Peter Piper repicked a peck of repickled peppers. He did!'
print(most_common_char(my_str) == 'e')