#--------------------------------------------------------------------
#-- Function Packing , Unpacking Argments Training ------------------
#--------------------------------------------------------------------

mySkills = {
    'Go' : "70%",
    'Python' : "80%",
    'Js' : "50%"
}

myTuple = ("Html" , "Css" , "Saas")



def show_skills(name ,*skills, **skillWithProgress) :
    print(f"Hello {name} Skills Without Progress:")
    
    for skill in skills :
        print(f"-{skill}")
        
    print("Skills with Progress :")
    
    for skill_key , skill_value in skillWithProgress.items() :
           print(f"{skill_key} => {skill_value}")
        
show_skills("Yousef" , *myTuple , **mySkills)        