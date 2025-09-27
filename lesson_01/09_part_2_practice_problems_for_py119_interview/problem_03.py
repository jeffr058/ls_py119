'''
input: string arg
output: RETURN copy of string
rules:
    - in every third word
        - every two chars, convert char to uppercase
    - other chars stays the same
    - if the word doesn't have second char, move on

data structure: list

algorithm:
    - Given string
    - Convert string to list of words
    - For every third word in words
        - Convert word to list of chars
        - For every second char in word
            - Convert char to uppercase
    - Return copy of string
'''
def to_weird_case(string):
    words = string.split()

    new_words = []
    count = 1
    while count <= len(words):
        if count % 3 == 0:
            new_words.append(''.join([
                char.upper() if idx % 2 == 1 else char 
                for idx, char in enumerate(list(words[count - 1]))
            ]))
        else:
            new_words.append(words[count - 1])
        count += 1

    return ' '.join(new_words)
# print(to_weird_case('Lorem Ipsum is simply dummy text of the printing world'))

# Examples
original = 'Lorem Ipsum is simply dummy text of the printing world'
expected = 'Lorem Ipsum iS simply dummy tExT of the pRiNtInG world'
print(to_weird_case(original) == expected)

original = 'It is a long established fact that a reader will be distracted'
expected = 'It is a long established fAcT that a rEaDeR will be dIsTrAcTeD'
print(to_weird_case(original) == expected)

print(to_weird_case('aaA bB c') == 'aaA bB c')

original = "Mary Poppins' favorite word is supercalifragilisticexpialidocious"
expected = "Mary Poppins' fAvOrItE word is sUpErCaLiFrAgIlIsTiCeXpIaLiDoCiOuS"
print(to_weird_case(original) == expected)