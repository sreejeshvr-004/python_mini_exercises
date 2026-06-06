students = []


student1={       
     "name":"sreejesh",
     "age":22
        
}
student2={
    "name":"amar",
    "age":21
}

#create
students.append(student1)
students.append(student2)

#read
for student in students:
    print(student)

#update
student1["age"] =23

#delete
students.remove(student2)

print("\nAfter the Update and delete:\n")

for student in students:
    print(student)