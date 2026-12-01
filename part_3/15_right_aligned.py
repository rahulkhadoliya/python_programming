# Please write a program which asks the user for a string and then prints it out so that exactly 20 characters are displayed. If the input is shorter than 20 characters, the beginning of the line is filled in with * characters.

# You may assume the input string is at most 20 characters long.

# Sample output
# Please type in a string: python

# **************python
# Sample output
# Please type in a string: alongerstring

# *******alongerstring
# Sample output
# Please type in a string: averyverylongstring

# *averyverylongstring

## Solution:

# input_string = input("Please type in a string:")
# count = 20
# count = 20 - len(input_string)
# print(f"*"*count + input_string)

input_string = input("Please type in a string:")
print(f"{input_string :*> 20}")
