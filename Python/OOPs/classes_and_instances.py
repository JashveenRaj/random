#class with __init__ constructor
class Student:

    def __init__(self,name,age,email):
        self.name = name
        self.age = age
        self.email = email

    def verify_age(self):
        return "Underage" if self.age<18 else "Grownup"

#Objects
student1 = Student("Jashveenraj", 22, "jash@gmail.com")
student2 = Student("Lakshmipathy", 17, "lp@gmail.com")

#Instances
print(student1.email)
print(student2.email)

print(student1.verify_age())
print(student2.verify_age())

#Instance directly called through class without object
print(Student.verify_age(student1))
print(Student.verify_age(student2))