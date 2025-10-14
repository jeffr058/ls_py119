# Problem 17
# Create a function that takes a list of integers as an argument. The function should determine the minimum integer value that can be appended to the list so the sum of all the elements equals the closest prime number that is greater than the current sum of the numbers. For example, the numbers in [1, 2, 3] sum to 6. The nearest prime number greater than 6 is 7. Thus, we can add 1 to the list to sum to 7.

# Notes:

# The list will always contain at least 2 integers.
# All values in the list must be positive (> 0).
# There may be multiple occurrences of the various numbers in the list.
'''
input: list of integers
output: integer as min value to add to list so sum of integers equals closes prime number > current sum
rules: 
- even if current sum is prime, get next prime
- prime is only divisible by itself and 1
- 1 is not a prime
- 2 is only even number that's a prime

mental model:
- Sum the numbers in the list
- Determine the next closest prime number
- Return the difference between prime number and sum

data structures:
- list

algorithm:
- Get total sum of numbers
- Figure out how to detect if the next number is prime
    - Increment current by 1
    - Handle if current is 3
    - Then check if current is divisible by 2 or 3 or 5
        - If not divisible, set as prime
- Return difference of prime and total

- 2, 3, 5, 7, 11, 13, 17, 19, 23, 29...
'''
def nearest_prime_sum(nums):
    total = sum(nums)
    current = total + 1
    while True:
        if current == 3 or current == 5:
            break
        
        if current % 2 != 0 and current % 3 != 0 and current % 5 != 0:
            break
        current += 1    
    
    return current - total
        
        
# Examples
print(nearest_prime_sum([1, 2, 3]) == 1)        # Nearest prime to 6 is 7
print(nearest_prime_sum([5, 2]) == 4)           # Nearest prime to 7 is 11
print(nearest_prime_sum([1, 1, 1]) == 2)        # Nearest prime to 3 is 5
print(nearest_prime_sum([2, 12, 8, 4, 6]) == 5) # Nearest prime to 32 is 37

# Nearest prime to 163 is 167
print(nearest_prime_sum([50, 39, 49, 6, 17, 2]) == 4)