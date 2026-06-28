#------------------
# String Indexing & Slicing 
# [1] All data in python is object 
# [2] object contain Elements
# [3] Every Element Has it's Own Index 
# [4] Python Use Zero Based Indexing   --- iNDEX sTART FROM 0 
# [5] Use Square Brackets To Access Element
# [6] Enable Accessing Part of Strings , Typles , lists
#---------------------------------------------------

# Indexing (Access single item )

myString = "I love Python"

print(myString[0]) # I
print(myString[10]) # h 

print(myString[-1]) # n => from the end
print(myString[-6]) # p => 6th from the end

# Slicing (Access Multiple Sequence items)
# [Start:End:Steps]  End not Encluded 

print(myString[0:5])  #I lov
print(myString[0:]) #I love Python
print(myString[:5]) # I lov Defult Value is 0 
print(myString[0::2]) # Ilv yhn  Step two  Default is 1
print(myString[::-1]) # nohtyP evol I  Reversed String