#----------------------
# -- Control Flow ----
#-- If , elif , else---
#-- Make Decisions ----
#----------------------

yourName = "Yousef"
yourCountry = "KSA"
courseName = "Python Course"
coursePrice = 100

if yourCountry == "Egypt" :
    
    print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and the price of the course is ${coursePrice - 80}')
    
elif yourCountry == "KSA" :
    
    print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and the price of the course is ${coursePrice - 60}')

else : 
        
    print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and the price of the course is ${coursePrice - 30}')


