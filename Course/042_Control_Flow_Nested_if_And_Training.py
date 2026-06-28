#--------------------------
#---- Nested IF -----------
#--------------------------

yourName = "Yousef"
yourCountry = "KSA"
isStudent = "Yes"
courseName = "Python Course"
coursePrice = 100

if yourCountry == "Egypt" or yourCountry == "KSA"  or yourCountry == "Qatar"  :
    
    if isStudent == "Yes" : 
        
        print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and because U R Student and From {yourCountry} the price of the course is ${coursePrice - 90}')
    else : 
        print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and because U R From {yourCountry} the price of the course is ${coursePrice - 80}')  
    
elif yourCountry == "Kwait" or yourCountry == "Lebnon"  :
    
    print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and the price of the course is ${coursePrice - 60}')

else : 
        
    print(f'Hello {yourName} You Are From {yourCountry} Your Course is \"{courseName}\" and the price of the course is ${coursePrice - 30}')