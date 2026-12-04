# # ## PART 1:
# # Retrieving the list of active courses
# # At the address https://studies.cs.helsinki.fi/stats-mock/api/courses you will find basic information about some 
# # of the courses offered by the University of Helsinki Department of Computer Science, in JSON format.

# # Please write a function named retrieve_all(), which retrieves the data of all the courses which are currently 
# # active (the field enabled has the value true). These should be returned as a list of tuples, in the following 
# # format:

# # Sample output
# # [
# #     ('Full Stack Open 2020', 'ofs2019', 2020, 201),
# #     ('DevOps with Docker 2019', 'docker2019', 2019, 36),
# #     ('DevOps with Docker 2020', 'docker2020', 2020, 36),
# #     ('Beta DevOps with Kubernetes', 'beta-dwk-20', 2020, 28)
# # ]
# # Each tuple contains the following fields from the original data:

# # the name of the course: fullName
# # name
# # year
# # the sum of the values listed in exercises
# # NB: It is essential that you retrieve the data with the function urllib.request.urlopen, or the automated tests 
# # may not work correctly.

# # NB2: The tests are designed so that they slightly modify the data retrieved from the internet, to make sure you 
# # do not hard-code your return values.


### PART 2:
# Retrieving the data for a single course
# Each course also has its own URL, where more specific weekly data about the course is available. The URLs follow 
# the format https://studies.cs.helsinki.fi/stats-mock/api/courses/****/stats, where you would replace the stars 
# with the contents of the field name for the course you want to access.

# For example, the data for the course docker2019 is at the address https://studies.cs.helsinki.fi/stats-mock/api/courses/docker2019/stats.

# Please write a function named retrieve_course(course_name: str), which returns statistics for the specified 
# course, in dictionary format.

# For example, the function call retrieve_course("docker2019") would return a dictionary with the following 
# contents:

# Sample output
# {
#     'weeks': 4,
#     'students': 220,
#     'hours': 5966,
#     'hours_average': 27,
#     'exercises': 4988,
#     'exercises_average': 22
# }
# The values in the dictionary are determined as follows:

# weeks: the number of JSON object literals retrieved
# students: the maximum number of students in all the weeks
# hours: the sum of all hour_total values in the different weeks
# hours_average: the hours value divided by the students value (rounded down to the closest integer value)
# exercises: the sum of all exercise_total values in the different weeks
# exercises_average: the exercises value divided by the students value (rounded down to the closest integer value)
# NB: See the notices in Part 1 of the exercise, as they apply here, too.

# NB2: The Python math module has a useful function for rounding down integers.


## Solution:

# Part1

import json
import urllib.request

def retrieve_all():
    data = urllib.request.urlopen("https://studies.cs.helsinki.fi/stats-mock/api/courses")
    data = data.read()
    data = json.loads(data)

    enabled_course = []
    for dic_details in data:
        if dic_details["enabled"] == True:
            enabled_course.append(tuple([dic_details["fullName"], dic_details["name"], dic_details["year"], sum(dic_details["exercises"])]))
        else:
            continue

    return enabled_course

# Part2

def retrieve_course(course_name : str):
    path = f"https://studies.cs.helsinki.fi/stats-mock/api/courses/{course_name}/stats"
    url_data = urllib.request.urlopen(path)
    url_data = url_data.read()
    url_data = json.loads(url_data)

    ## Loaded data in url_data variable :
    # {'0': {'students': 220, 'hour_total': 286, 'exercise_total': 218, 'hours': [None, 176, 11, 3, 1, 1, None, None, 6]}, 
    #  '1': {'students': 176, 'hour_total': 2421, 'exercise_total': 2748, 'hours': [None, 6, 3, 3, 4, 9, 5, 8, 13, 4, 28, 
    #  1, 14, 2, 3, 20, 2, 4, 3, None, 15, 1, 1, None, 6, 5, None, 1, 2, None, 8, None, None, None, None, 1, None, None, None, 
    #  None, 2, 2]}, '2': {'students': 143, 'hour_total': 1862, 'exercise_total': 1343, 'hours': [None, 1, 1, 5, 5, 8, 8, 3, 10, 
    #  7, 21, 1, 11, 6, 1, 11, 7, 2, 4, None, 10, None, None, None, 4, 3, 1, None, None, None, 3, 2, None, None, None, 5]}, 
    #  '3': {'students': 99, 'hour_total': 1397, 'exercise_total': 679, 'hours': [None, 1, 2, 1, 2, 4, 7, 5, 10, 1, 17, 1, 3, 3, 
    #  5, 7, 2, 1, 1, None, 8, None, 1, None, 3, 3, 1, None, None, None, 1, None, 1, None, None, 8]}}
   
    # retrieve_course's return a dictionary as following:
    # {
    # 'weeks': 4,
    # 'students': 220,
    # 'hours': 5966,
    # 'hours_average': 27,
    # 'exercises': 4988,
    # 'exercises_average': 22
    # }

    course_details = {}
    course_details["weeks"] = len(url_data)
    course_details["students"] = 0
    course_details["hours"] = 0
    course_details["hours_average"] = 0
    course_details["exercises"] = 0
    course_details["exercises_average"] = 0

    num_of_students = []
    for week, course in url_data.items():
        for key, values in course.items():
            if key == "students":
                num_of_students.append(course["students"])
            if key == "hour_total":
                course_details["hours"] += course["hour_total"]           
            if key == "exercise_total":
                course_details["exercises"] += course["exercise_total"]
            
            
            
    course_details["students"] = max(num_of_students)
    course_details["hours_average"] = course_details["hours"]//course_details["students"]
    course_details["exercises_average"] = course_details["exercises"]//course_details["students"]
            
    return course_details


if __name__ == "__main__":
    # print(retrieve_all())
    print(retrieve_course('docker2019'))
