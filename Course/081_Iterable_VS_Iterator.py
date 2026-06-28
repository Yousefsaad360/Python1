#----------------------------
#-- Iterable vs Iterator-----
#----------------------------

# Iterable 
# [1] Object Conains Data That Can Be Iterated Upon
# [2] Examples (Strings , List , Set , Tuple , Dictionary )
#----------------------------------------------------------
# Iterator 
# [1] Object Used To Iterare Over Iterable Using next() Method Return 1 Element At A time
# [2] You Can Generate Iterator From Iterable When Using iter() Method 
# [3] For Loop Already Calls iter() Method on The Iterable Behind The Scene
# [4] Gives "StopIteration" If Theres No Next Element
#----------------------------------------------------------------------------------------

myString = "Yousef"
myList = [1,2,3,4,5,6]

for letter in myString:
    print(letter , end=" ")
    
for num in myList:
    print(num , end=" ")
     
print('#' * 50)     
     
      
myIterator = iter(myString) 

print(next(myIterator))        # Y
print(next(myIterator))       # o
print(next(myIterator))       # u
print(next(myIterator))       # s
print(next(myIterator))       # e
print(next(myIterator))       # f
# print(next(myIterator))    Error because The stopiterator is end

print('#' * 50)     


for l in iter("Saad"):
    print(l , end=" ")




   