""" Part 4: Challenge
Create a function called find_student_age(school, student_name) that returns the student’s age, no matter which class they are in.
Test it with several names."""

def find_student_age(school, student_name):
    for key,info in school.items():
        if student_name in info["students"]:
            return info["students"][student_name]
    return None