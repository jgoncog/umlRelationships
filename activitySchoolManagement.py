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

# Testing the inherited features
student = Student("Lina", 20)
teacher = Teacher("Mona", 30)

print(f"Name: {student.get_name()}")
print(f"Age: {student.get_age()} (note this age is privately accessed)")
student.study()
student.role()

print('\n')

print(f"Name: {teacher.get_name()}")
print(f"Age: {teacher.get_age()} (note this age is privately accessed)")
teacher.teach()
teacher.role()

print('\n')