#--------------------------------
#-- Type Conversion -----
#--------------------------------

# str() 

a = 10 
print(type(a)) # <class 'int'>
print(type(str(a))) # <class 'str'>

print('#' * 40) 

# tuple()

b = "Yousef" # String
c = [1,2,3,4,5] # List
d = {"A" , "B" , "C"} # Set
e = {"A" : 1 , "B" :2} # Dictionary

print(tuple(b))
print(tuple(c))
print(tuple(d))
print(tuple(e))


print('#' * 40) 

# List()

b = "Yousef" # String
c = (1,2,3,4,5) # tuple
d = {"A" , "B" , "C"} # Set
e = {"A" : 1 , "B" :2} # Dictionary

print(list(b))
print(list(c))
print(list(d))
print(list(e))

print('#' * 40) 

# Set()

b = "Yousef" # String
c = (1,2,3,4,5) # tuple
d = ["A" , "B" , "C"] # List
e = {"A" : 1 , "B" :2} # Dictionary

print(set(b))
print(set(c))
print(set(d))
print(set(e))


print('#' * 40) 

# Dict()

b = "Yousef" # String
c = (("one",1) , ("Two" , 2) , ("Three" , 3) ) # tuple
d = [["A" ,1] , ["B", 2]] # List

print(dict(c))
print(dict(d))
