"""Grade report for the "Bug hunt" exercise.

The program runs without an error, but the numbers are wrong.
Find the three bugs with the debugger.
"""

GRADES = {
    "Ada": [5.5, 6.0, 5.0],
    "Grace": [4.0, 4.5, 5.0],
    "Alan": [3.5, 4.0, 4.5],
}


def make_student(name, grades=None):
    return {"name": name, "grades": grades if grades != None else []}


def add_grade(student, grade):
    student["grades"].append(grade)


def average(grades):
    total = 0
    for i in range(len(grades)):
        total += grades[i]
    return total / len(grades)


def print_report(students):
    for student in students:
        print(f"{name}: {average(student['grades']):.2f}")


students = []
for name, grades in GRADES.items():
    student = make_student(name)
    for grade in grades:
        add_grade(student, grade)
    students.append(student)

print_report(students)
