#Dictionary 
students = {
    "Vishal": 18,
    "Rahul": 19,
    "Aman": 20
}

print("Original Dictionary:", students)

#Add & Update Data

students["Rohit"] = 21


students["Vishal"] = 22

print("After Add & Update:", students)

#remove the data
# Remove using pop
students.pop("Rahul")

# Remove using 

del students["Aman"]

print("After Deletion:", students)

#search operation 

name = "Vishal"

if name in students:
    print(name, "found with age", students[name])
else:
    print("Not Found")