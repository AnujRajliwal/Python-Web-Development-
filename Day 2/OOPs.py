#Class : A class is a blueprint or template used to create objects.
# bject : An object is an instance of a class.
#_init_() :__init__() is a special method in Python that runs automatically whenever we create an object of a class.

class Student:
    def __init__(self):
        self.name = "Rahul"
        self.age = 21

s1 = Student()
print(s1.name)
print(s1.age)

#Create a class with name car 
class Car:
    def __init__(self, name, model, year):
        self.name = name
        self.model = model
        self.year = year
c1 = Car("BMW", "M4", 2025)
print(c1.name)
print(c1.model)
print(c1.year)

#Create object of human class display it's information using display_info() function
class Human:
    def __init__(self, name , age):
        self.name =  name 
        self.age = age 
        
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
h1 = Human("Anuj",21)
h2 = Human("Rahul",21)
h1.display_info()
h2.display_info()

#use Hasattr() function to check if the object has a particular attribute or not.
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

h1 = Human("Anuj", 21)
print(hasattr(h1, "name"))
print(hasattr(h1, "age"))
print(hasattr(h1, "city")) 

#Display the fllowing information using the object of the class
class car:
    def __init__(self, model, Brand , Fuel_type, Price):
        self.model = model
        self.Brand = Brand
        self.Fuel_type = Fuel_type
        self.Price = Price
    def display_info(self):
        print("Model:", self.model)
        print("Brand:", self.Brand)
        print("Fuel Type:", self.Fuel_type)
        print("Price:", self.Price)
        #to display the price after 10% discount we can use the following code
        discount = self.Price * 10 / 100
        final_price = self.Price - discount
        print("Price after 10% discount:", final_price)
        
c1 = car("M4", "BMW", "Petrol", 30000000)
c2 = car("A8", "Audi", "Diesel", 20000000)
c1.display_info()
c2.display_info()



