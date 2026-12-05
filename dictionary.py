'''
student =  {"name": "Anuj", "Branch": "AIDS", "RTU Roll": "23EARAD020", "Email":"xyz@gmail.com"}
#check the type of object 
print(type(student))
#printing the dictionary object 
print(student)

#operations on dictionary
#Add
student["CGPA"]= 8 
student["Batch"] = "2023 - 2027"
print(student)

#update the content 
student["CGPA"] = 9.5
print(student)

#Delete the content 
del student["Batch"]
print(student) 

#checking the number of the object 
print(len(student))

#Get all the items from a dictionary
print(student.items())

#Get all the values from a dictionary 
print(student.values())

#Get all the keys from a dictionary
print(student.keys())

#clear the dictionary
print(student.clear())
'''

line = "A futures contract is a derivative but the futures exchange doesn't call them derivatives they call them futures."
s = line.split()
print(s)
freq = {}
for i in s:
    if i in freq: 
        freq[i] += 1
    else:
        freq[i] = 1
print(freq)
        
