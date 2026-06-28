#------------------------------------
#--- Dictionary Methods------------
#-----------------------------------

# clear() , copy() , update() , keys() , values()


a = {
    "name" : "Yousef"
}

print(a) #{'name': 'Yousef'}

a.clear()
print(a) #{}

print('=' * 40)


main ={
    "name" : "Ahmed"
}

b = main.copy()

print(b) # {'name': 'Ahmed'}

main['age'] = 24

print(main) #{'name': 'Ahmed', 'age': 24}
print(b) #{'name': 'Ahmed'}

print('=' * 40)

c = {"name" : "Yousef" }

c.update({"age" : 24 , "Skills" : "Ko"})

print(c) #{'name': 'Yousef', 'age': 24, 'Skills': 'Ko'}

print('=' * 40)

languages = {
    "one" : {
        "name" : "Html",
        "progress" : "95%" ,
    },
    "two" : {
        "name" : "Css",
        "progress" : "95%" ,
    },
    "three" : {
        "name" : "JS",
        "progress" : "90%" ,
    },
    
}

print(languages.keys())
print(languages.values())