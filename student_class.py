class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)



student1=Student("Sreejesh",22)
print(student1.name)
print(student1.age)

student2=Student("Amar",25)
student2.display()