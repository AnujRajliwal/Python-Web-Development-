# Create a set 
companies = {"Google", "Microsoft", "Apple", "Amazon", "Facebook"}
print(companies)

'''
consider the list: [12 , 45,65,65,87,98,65] 
convert the above list to a set type object
'''

list1 = [12, 45, 65, 65, 87, 98, 65]
set1 = set(list1)
print(set1)

#Create a blank set. Check the type of the object using the type() function.
set2 = set()
print(type(set2))

#count the number of elements 
print(len(set1))

#get the maximum value from the set
print(max(set1))

stock = {"APPLE", "MSFT", "GOOGLE", "AMAZON"}
print(max(stock))

#get the minimum value from the set
print(min(set1))
print(min(stock))

#delete the element from the set
set1.remove(65)
stock.discard("AMAZON")
print(stock)
print(set1)

#Add an element to the set
set1.add(100)
print(set1)

'''
#delete the whole set
del set1
print(set1)
'''

#create union of two sets
setA = {1, 2, 3, 4, 5}
setB = {4, 5, 6, 7, 8}  
print(setA.union(setB))
print(set1.union(stock))

#create intersection of 2 sets 
print(setA.intersection(setB))

#
