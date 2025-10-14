# Problem 15
# Create a function that takes a string argument that consists entirely of numeric digits and computes the greatest product of four consecutive digits in the string. The argument will always have more than 4 digits.
'''
input: num string
output: integer, greatest product of 4 consecutive digits 
rules:
- arg will always have > 4 digits

data structures:
- list of digits (either int or str)
- list of products (to choose greatest product from)

mental model:
- Go through the number, 4 digits at a time, and determine which group of 4 digits has the greatest product when multiplied together
    - Start at the first position and group with the next 3 
    - Go through each digit as the starting digit until the end of the number is the last digit in the group

algorithm:
Convert string to list of int digits
For digit in digits
    Group it with the next 3 digits (idx:idx + 4)
        * If the group of digits is less than 4, break
        * Convert group to string and check length
    Multiply all the digits
    Add the product to products (list)
Determine the greatest product

012345
23456
[0:4] -> 2345
[1:5] -> 3456
[2:6] -> 456
'''
def greatest_product(num_string):
    digits = [int(num) for num in num_string]
    
    products = []
    for idx in range(len(digits)):
        group = digits[idx:idx + 4]
        if len(group) < 4:
            break
        first, second, third, fourth = group
        products.append(first * second * third * fourth)
    
    return max(products)

# Examples
print(greatest_product('23456') == 360)      # 3 * 4 * 5 * 6
print(greatest_product('3145926') == 540)    # 5 * 9 * 2 * 6
print(greatest_product('1828172') == 128)    # 1 * 8 * 2 * 8
print(greatest_product('123987654') == 3024) # 9 * 8 * 7 * 6