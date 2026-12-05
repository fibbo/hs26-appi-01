"""Fixed version of bug_hunt.py."""

GRADES = {
    "Ada": [5.5, 6.0, 5.0],
    "Grace": [4.0, 4.5, 5.0],
    "Alan": [3.5, 4.0, 4.5],
}


def make_student(name, grades=None):
    # Bug 1: a default list is created once and shared by every call.
    return {"name": name, "grades": grades if grades is not None else []}


def add_grade(student, grade):
    student["grades"].append(grade)


def average(grades):
    total = 0
    # Bug 2: range(len(grades) - 1) skipped the last grade.
    for grade in grades:
        total += grade
    return total / len(grades)


def print_report(students):
    for student in students:
        # Bug 3: `name` was the global loop variable, always the last student.
        print(f"{student['name']}: {average(student['grades']):.2f}")


def main():
    students = []
    for name, grades in GRADES.items():
        student = make_student(name)
        for grade in grades:
            add_grade(student, grade)
        students.append(student)

    print_report(students)


if __name__ == "__main__":
    main()
