#-------------------------
# Advanced dict Loop

skills = {
    "Html" : "40%",
    "Css" : "70%",
}

for main_key , main_value in skills.items() :
    print(f"{main_key} => {main_value}")


print('#' * 50)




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


for main_key , main_value in peoples.items() :
    print(f"{main_key} skill progress is :")
    
    for child_key , child_value in main_value.items() :
       print(f"{child_key} =>> {child_value}") 