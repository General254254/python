student_data = [
    {
        "name" : "Ruth",
        "roll_no" : 10,
        "age" : 20,
        "course" : "Python"
     },
    {
        "name" : "Liv",
        "roll_no" : 20,
        "age" : 30,
        "course" : "Java"
    }
]
def add_new_student(name, roll_no, age, course):
    student_data.append({
        "name" : name,
        "roll_no" : roll_no,
        "age" : age,
        "course" : course
    })

add_new_student("Liz",22,18,"C++")

print(student_data)
print(student_data[2])