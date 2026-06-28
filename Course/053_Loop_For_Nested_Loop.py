#-------------------------------------------
#----- For Nested Loop ---------------------
#-------------------------------------------

# people = ["Yousef" , "Ahmed" ,"Kamal"]
# skills = ["Html" , "Css" , "Js"]

# for person in people : 
#     print(person) # Outer loop
    
#     for skill in skills :
#         print(skill) # inner loop 
        
        
peoples  = {
    "Ahmed" : {
        "Html" : "70%",
        "Css"  : "80%",
        "Js"   : "90"
    },
    "Yousef" : {
        "Html" : "30%",
        "Css"  : "57%",
        "Js"   : "60"
    },
    "Kamal" : {
        "Html" : "90%",
        "Css"  : "70%",
        "Js"   : "60"
    },
}
 
for person in peoples:
    print(f"the Skills {person} have is :") 
     
    for skill in peoples[person] :
        print(f"{skill} => {peoples[person][skill]}" )       
        
        