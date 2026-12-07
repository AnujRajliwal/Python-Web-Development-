#Define local variable 
def Student():
    name = "Anuj"
    print(name)
Student()

#If we try to access the local variable outside the function, it will give an error

#Define global variable
name = "Anuj"
def Student():
    print(name)
Student()
print(name)
#if we define a global variable we can access the variable inside or outside the function.

#let's define a global variable and local variable 
name = "Rahul"
def Student():
    name = "Anuj"
    print("Local name:",name)
Student()
print("Global Name:",name)


#Nested Function
#It is a function that is defined inside the another function 
def College():
    def Student():
        name = "Rohan"
        print("This is inside function",name)
    Student()
    print("This is outside function",name)
College()

#Nonlocal Variable
#A variable that is defined inside the nested function but not in the local function is called non Local Variable.
def outer():
    x = 20
    def inner():
        nonlocal x
        x= 30
        print("inner",x)
    inner()
    print("outer",x)
outer()
'''Step-by-step explanation
1. outer() creates a variable x = 10.
2. inner() is defined inside outer().
3. nonlocal x tells Python that we want to use the existing x from the enclosing function.
4. x = 20 modifies that existing variable.
5. Both print statements now display 20.'''

#