students = []


def add_student(name):
    students.append(name)
    print("Student added successfully!")


def display_students():
    print("Student List:", students)


def search_student(name):
    if name in students:
        print("Student Found:", name)
    else:
        print("Student Not Found")


add_student("Arun")
add_student("Kumar")
display_students()
search_student("Arun")
