Student_marks = {
    'Ruth' : 72,
    'Joy' : 84,
    'John' : 70,
    'David' : 60,
    'Hellen' : 91,
    'Jane' : 45,
    'Liv' : 67,
    'ken' : 59
}
Student_grades = {}


for student, mark in Student_marks.items():
    if mark > 90:
        Student_grades[student] = "A+"
    elif mark > 80:
        Student_grades[student] = "A"
    elif mark > 70:
        Student_grades[student] = "B+"
    elif mark > 60:
        Student_grades[student] = "B"
    elif mark > 50:
        Student_grades[student] = "C"
    elif mark >= 40:
        Student_grades[student] = "D"
    else:
        Student_grades[student] = "F"

print(Student_grades)



