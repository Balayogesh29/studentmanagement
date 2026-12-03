students = []


def add_student(name):
    students.append(name)
    print("Student added successfully!")


def display_students():
    print("Student List:", students)


add_student("Arun")
add_student("Kumar")
display_students()
