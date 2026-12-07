#Inheritance: Inheritance is a mechanism in OOPS that allows a class to inherit properties and methods from another class.
# Single Inheritance: A class can inherit from a single parent class.
class Student:
    def __init__(self):
        self.name = "Anuj"
        self.age = 21
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
class School(Student):
    def __init__(self):
        super().__init__()
        self.school = "ABC School"
    def display_info(self):
        super().display_info()
        print("School:", self.school)
n1 = School()
n1.display_info()


#Multiple Inheritance: A class can inherit from multiple parent classes.
class flyer:
    def fly(self):
        print("Flying")
class swimmer:
    def swim(self):
        print("Swimming")
class duck(flyer, swimmer):
    pass
d1 = duck()
d1.fly()
d1.swim()

#Multilevel Inheritance: A class can inherit from a parent class, which in turn inherits from another parent class.
# Grandparent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)
# Parent class
class Employee(Person):
    def __init__(self, name, age, emp_id):
        super().__init__(name, age)
        self.emp_id = emp_id

    def display_employee(self):
        print("Employee ID:", self.emp_id)
# Child class
class Manager(Employee):
    def __init__(self, name, age, emp_id, team_size):
        super().__init__(name, age, emp_id)
        self.team_size = team_size

    def display_manager(self):
        print("Team Size:", self.team_size)

m1 = Manager("Anuj", 21, 101, 10)
m1.display_person()
m1.display_employee()
m1.display_manager()

