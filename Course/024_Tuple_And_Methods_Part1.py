#---------------------------
#--- Tuple---
#--------------------

#[1] Tuple Items Are Enclosed in Parentheses
#[2] You Can Remove The Parentheses If you want
#[3] Tuple Are Orderd , To Use Index To Access Item
#[4] Tuple Are Immutable => You Can't Add or Delete
#[5] Tuple Items Is Not Unique
#[6] Tuple Can Have Different Data Types
#[7] Operators Used in Strings and Lists Available In Tuples
#-----------------------

#Tuple Syntax & Type Test
myAwesomeTupleOne = ("Yousef" , "Said")
myAwesomeTupleTwo = "Yousef" , "Said"

print(myAwesomeTupleOne)
print(myAwesomeTupleTwo)

print(type(myAwesomeTupleOne))
print(type(myAwesomeTupleTwo))

# Tuple Indexing 

myAwesomeTupleThree = (1,2,3,"One","Two","Three")

print(myAwesomeTupleThree[0])
print(myAwesomeTupleThree[1])
print(myAwesomeTupleThree[-1])

#Tule Assign Values

myAwesomeTupleFour = (1,3,4,6,5)

# myAwesomeTupleFour[1] = "Three"

# print(myAwesomeTupleFour)  # #[4] Tuple Are Immutable => You Can't Add or Delete
