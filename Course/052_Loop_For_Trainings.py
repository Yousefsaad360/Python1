#-------------------------------------
#--- Loop => For ---------------------
#--- Trainings -----------------------
#-------------------------------------

#Range 

myRange = range(1,51)

for number in myRange :
    print(number)
    

# Dictionary 

mySkills = {
    "Html" : "50%",
    "Css" : "70%",
    "PHP" : "80%",
    "JS" : "60%",
    "Python" : "90%",
}    

for skill in mySkills :
    print(f"The Progress in Lang {skill} is {mySkills[skill]}")