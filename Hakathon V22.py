# Task 4: Boolean AND Operation
# Instructions:
# Given two boolean values a and b, store the result of a and b in result.
# Test Cases:
# assert result == True when a = True, b = True
# assert result == False when a = True, b = False

a = True
b = True

print(a or b)

a = True
b = False

print(a and b)

# Task 5: Logical OR Operation
# Instructions:
#  Given two boolean values a and b, store the result of a or b in result.
# Test Cases:
#  assert result == True when a = False, b = True
#  assert result == False when a = False, b = False


a = False
b = True

print(a or b)

a = False
b = False

print(a and b)

# Task 8: While Loop Counter

# Instructions:
#  Use a while loop to count from 1 to 5 and print all of the numbers in the terminal.
# Test Cases:
#  Terminal:
# 1
# 2
# 3
# 4
# 5

i = 1
while i < 5+1:
    print(i)
    i += 1


# Extra 1: List Length
# Instructions:
#  Get the length of a list and store it in result.
# Test Cases:
#  assert result == 3 when list = [1, 2, 3]
#  assert result == 0 when list = []

nums = [1,2,3]
result = len(nums)
print(result)


# Extra 2: Find the Largest Number in a List
# Instructions:
#  Given a list of numbers, find the largest number and store it in result.
# Test Cases:
#  assert result == 9 when list = [3, 7, 9, 2]
#  assert result == 5 when list = [5, 3, 1]


num = [6 , 8, 110 , 6 , 3]
print(max(num))

# Boss 2: Count Vowels
# Instructions:
# Write a function count_vowelsads(s) that takes a string
#  and returns the number of vowels (a, e, i, o, u, both 
# uppercase and lowercase) in it. The function should:
# Accept a string as input.
# Ignore case when counting vowels.
# Test Cases:
# assert count_vowels("hello") == 2 
# assert count_vowels("AEIOU") == 5 
# assert count_vowels("Python") == 1 
# assert count_vowels("bcd") == 0 
# assert count_vowels("The Quick Brown Fox") == 5


def count_vowelsads(s):
    count = 0

    for i in s.lower():
        if i in 'aeiou':
            count +=1
    return count

print(count_vowelsads('PHYTON'))

# Boss 3: Password Strength Checker 
# Instructions:
#  Create a function that checks the strength of a given password.
# The password is considered:
# "Weak" if its length is less than 6
# "Medium" if:
# length is at least 6
# contains at least 1 letter and 1 digit
# "Strong" if:
# length is at least 8
# contains at least 1 uppercase letter
# contains at least 1 lowercase letter
# contains at least 1 digit


def password(passw):
    up = 0
    lo = 0
    dig = 0

    for i in passw:
        if i == i.upper():
            up += 1

        elif i == i.lower():
            lo += 1
        elif i in '1234567890':
            dig += 1

    if passw >= len(6):
        print('Weak')

    elif passw <= len(6):
        print('Medium')

    elif passw == dig and passw == lo and passw == up:
        print('Strong')

    print(password(''))