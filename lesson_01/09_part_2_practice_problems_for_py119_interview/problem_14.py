# Problem 14
# Create a function that takes a single integer argument and returns the sum of all the multiples of 7 or 11 that are less than the argument. If a number is a multiple of both 7 and 11, count it just once.

# For example, the multiples of 7 and 11 that are below 25 are 7, 11, 14, 21, and 22. The sum of these multiples is 75.

# If the argument is negative, return 0.
'''
input: integer
output: new integer
rules:
- return value is sum of all multiples of 7 and 11 less than input integer
- if a number is multiple of both 7 and 11, count it only once
- if input integer is negative, return 0

data structures:
- list of multiples
- set of multiples

algorithm:
*If integer less than or equal to 0, return 0

Get multiples of 7 up to and excluding integer
Get multiples of 11 up to and excluding integer
Add multiples to set of unique multiples
Sum the unique multiples

For num in range from 7 to integer
    If num is divisible by 7
        Add to multiples set
'''
def seven_eleven(integer):
    return sum({
        num 
        for num in range(7, integer) 
        if num % 7 == 0 or num % 11 == 0
    })
    
# Examples
print(seven_eleven(10) == 7)
print(seven_eleven(11) == 7)
print(seven_eleven(12) == 18)
print(seven_eleven(25) == 75)
print(seven_eleven(100) == 1153)
print(seven_eleven(0) == 0)
print(seven_eleven(-100) == 0)