from abc import ABC, abstractmethod

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  # Private attribute

    def get_name(self):
        return self.name

    def get_age(self):
        return self.__age

    @abstractmethod
    def role(self):
        pass

class Student(Person):
    def study(self):
        print(f'{self.get_name()} is studying')

    def role(self):
        print(f'{self.get_name()} is a student')

class Teacher(Person):
    def teach(self):
        print(f"{self.get_name()} is teaching")

    def role(self):
        print(f'{self.get_name()} is a teacher')

class Principal(Person):
    def manage_school(self):
        print(f'{self.get_name()} is managing the school')

    def role(self):
        print(f'{self.get_name()} is the principal')

class GuidanceCounselor(Person):
    def assist_students(self):
        print(f'{self.get_name()} are assisting student')

    def role(self):
        print(f'{self.get_name()} is the guidance counselor')

# Testing the inherited features
student = Student("Lina", 20)
teacher = Teacher("Mona", 30)
principal = Principal("Mr. X", 55)
guidancecounsel = GuidanceCounselor("Mrs. Jana", 45)

print(f"Name: {student.get_name()}")
print(f"Age: {student.get_age()} (note this age is privately accessed)")
student.study()

print('\n')

print(f"Name: {teacher.get_name()}")
print(f"Age: {teacher.get_age()} (note this age is privately accessed)")
teacher.teach()

print('\n')

print(f'Name: {principal.get_name()}')
print(f'Age: {teacher.get_age()}')
principal.manage_school()

print('\n')

print(f'Name: {guidancecounsel.get_name()}')
print(f'Age: {guidancecounsel.get_name()}')
guidancecounsel.assist_students()

print("\n")

objects = [student, teacher, principal, guidancecounsel] # Makes every object into one class

for i in objects: # Loops through the object class
    i.role() # Calls the role method from student to guidancecounsel
    