#advance level 

students = (
    ("Vishal", 18),
    ("Rahul", 19),
    ("Aman", 20)
)

for name, age in students:
    print("Name:", name, "Age:", age)


    #Search Student by Name

    search_name = "Rahul"

for name, age in students:
    if name == search_name:
        print("Found:", name, age)


        # sort student by age 

        sorted_students = sorted(students, key=lambda x: x[1])
print("Sorted by Age:", sorted_students)

