#-----------------
#-- Tuple---
#-----------------

#Tuple With One Element

a = ("Yousef" ,)
b = "Yousef" , 

print(type(a))
print(type(b))

print(len(a))
print(len(b))

#Tuple Concatenation 

c = (1,2,3)
d = ("One" , "Two" , "Three")

e = c + d

print(e)

e = c + (True , "Yousef") + d 

print(e)


#Tuple , list , String repeat

myString = "Yousef" 
myList = [1,2,3]
myTuple = ("One" , "Two")

print(myString*6) 
print(myList*6) 
print(myTuple*6) 

# Methods

# count() , index() , 

x = (1,2,3,4,1,4,1,5,3,1)

print(x.count(1))  #4


y = (1,"One",2,"Two" ,3,4,5,6)

print(y.index(3))

print(f"The Position of Index is : {y.index(3)}")
print("The Position of Index is : {:d}" .format(y.index(3)))

# Tuple Destruct

i = (1,2,3,4)

h , k , l , _ = i

print(h)
print(k)
print(l)
 