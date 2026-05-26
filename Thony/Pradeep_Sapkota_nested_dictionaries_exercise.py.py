""" Step 1: Create
Create a nested dictionary named school with the following structure:

school = {
    "class1": {
        "teacher": "Ms. Lee",
        "students": {"John": 15, "Emma": 14, "Liam": 15}
    },
    "class2": {
        "teacher": "Mr. Smith",
        "students": {"Olivia": 14, "Noah": 15, "Ava": 14}
    }
}
Step 2: Access
Print the teacher of class2.

Print all students in class1.

Print the age of Emma.

Step 3: Modify
Add a new student "Sophia": 13 to class1.

Change Mr. Smith’s name to Mr. Brown.

Add a new class called class3 with at least 2 students.

Step 4: Delete
Remove "Noah" from class2.

Delete the entire class3.

Step 5: Search and Display
Ask the user to enter a student’s name and print which class they belong to.
(Hint: You’ll need to loop through the dictionary.)

Print all student names and their ages from all classes.

Part 3: Reflection
In a short paragraph (4–5 sentences), answer:

What advantages do nested dictionaries offer compared to flat dictionaries or lists?

What problems could arise when working with deeply nested data structures?

Part 4: Challenge
Create a function called find_student_age(school, student_name) that returns the student’s age, no matter which class they are in.
Test it with several names.

Submission
Submit the following:
Your Python file YOUR_NAME_nested_dictionaries_exercise.py
A report (Word or PDF) with your research answers and reflection """


""" Challenge """
def find_student_age(school, student_name):
    for key,info in school.items():
        if student_name in info["students"]:
            return info["students"][student_name]
    return None
""" Step 1 """
school = {
    "class1": {
        "teacher": "Ms. Lee",
        "students": {"John": 15, "Emma": 14, "Liam": 15}
    },
    "class2": {
        "teacher": "Mr. Smith",
        "students": {"Olivia": 14, "Noah": 15, "Ava": 14}
    }
}
"""Step 2"""
print(school["class2"]["teacher"])
print(school["class1"]["students"])
print(school["class1"]["students"]["Emma"])
"""Step 3"""
school["class1"]["students"]["Sophia"]=13
school["class2"]["teacher"]="Mr. Brown"
school["class3"]={"students":{"Brandon":21,"Aina":40}}
"""Step 4"""
del school["class2"]["students"]["Noah"]
del school["class3"]
"""Step 5 """
a=str(input("Enter student's name: ")).title()
found = False 
for key, info in school.items() :
    if a in info["students"]:
        print(f"{a} is in {key}")
        found = True
        break
if not found:
    print(f"{a} is not found.")
for key, info in school.items():
    print(f"\n{key}")
    for students, age in info["students"].items():
        print(f"{students}: {age}")
print("\n")
print("Emma's age:", find_student_age(school, "Emma"))
print("Sophia's age:", find_student_age(school, "Sophia"))
print("Olivia's age:", find_student_age(school, "Olivia"))
print("Liam's age:", find_student_age(school, "Liam"))
print("Aashis's age:",find_student_age(school,"Aashis"))


