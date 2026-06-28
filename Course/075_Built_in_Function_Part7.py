#-----------------------------------
#--- Built In Function -------------
#-----------------------------------

# enumerate() => enumerate(iterable , start= 0=>default) دا بيعمل عداد كاونتر
# help() => بيجبلك معلومات عن اي فانكشن انت مش عارف عنها حاجه
# reversed() => بيعكس اي حاجه 
#-------------------------------------------------------------------------------

# enumerate(iterable , start)

mySkills = ["Html" , "Css" , "Python" , "SQL"]

mySkillsWithCounter = enumerate(mySkills,start=1)

for counter ,skill in mySkillsWithCounter :
    print(f"{counter}- {skill}")
    


print('#' * 40)

# print(help(print))    


# reversed(iterable)

myString = "Yousef"

# print(reversed(myString))

for letter in reversed(myString):
    print(letter)

print('#' * 40)

myList =["Html" , "Css" , "Python" , "SQL"]


for s in reversed(myList):
    print(s)

 