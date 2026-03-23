#advance level 

students = {
    "Vishal": {"age": 18, "marks": 85},
    "Rahul": {"age": 19, "marks": 90},
    "Aman": {"age": 20, "marks": 78}
}

#Add Student
def add_student(name, age, marks):
    students[name] = {"age": age, "marks": marks}

#Update Student
def update_student(name, age=None, marks=None):
    if name in students:
        if age:
            students[name]["age"] = age
        if marks:
            students[name]["marks"] = marks

#Delete Student
def delete_student(name):
    if name in students:
        del students[name]

#Search Student
def search_student(name):
    return students.get(name, "Not Found")

#Display All
def display_students():
    for name, details in students.items():
        print(name, "->", details)

#opper Student
def topper():
    top = max(students, key=lambda x: students[x]["marks"])
    print("Topper:", top, students[top])

#Average Marks
def average_marks():
    total = sum(s["marks"] for s in students.values())
    print("Average Marks:", total / len(students))

#Sort by Marks
def sort_by_marks():
    sorted_data = sorted(students.items(), key=lambda x: x[1]["marks"])
    print("Sorted:", sorted_data)

    print("Search:", search_student("Rahul"))

display_students()
topper()
average_marks()
sort_by_marks()


