# Let's have a look at a JSON file, which contains some information about students in the following format:

# [
#     {
#         "name": "Peter Pythons",
#         "age": 27,
#         "hobbies": [
#             "coding",
#             "knitting"
#         ]
#     },
#     {
#         "name": "Jean Javanese",
#         "age": 24,
#         "hobbies": [
#             "coding",
#             "rock climbing",
#             "reading"
#         ]
#     }
# ]
# Please write a function named print_persons(filename: str), which reads a JSON file in the above format, and 
# prints the contents as shown below. The file may contain any number of entries.

# Sample output
# Peter Pythons 27 years (coding, knitting)
# Jean Javanese 24 years (coding, rock climbing, reading)

# The hobbies should be listed in the same order as they appear in the JSON file.


## Solution:

import json

def print_persons(filename : str):

    with open(filename) as file_data:
        data = file_data.read()

    details = json.loads(data)
    # print(student_details) # checking output formate
    for student_details in details:
        print(f"{student_details['name']} {student_details['age']} years ({', '.join(student_details['hobbies'])})")

if __name__ == "__main__":
    print_persons('file1.json')