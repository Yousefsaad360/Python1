#----------------------------------------------------
#-- Function Packing , Unpacking Arguments **KWArgs--
#----------------------------------------------------

mySkills = {
    'Html' : "70%",
    'Css'  : "50%",
    'js'   : "80%"
}



def show_skills(**skills) : 
    print(type(skills))
    for skill , value in skills.items():
        print(f"{skill} => {value}")


show_skills(Html = "80%" , Css = "60%" , Js = "70%")

print('#' * 50)

show_skills(**mySkills)