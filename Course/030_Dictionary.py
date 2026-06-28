#---------------------
#--- Dictionary-------
#---------------------

#[1] Dictionary Items Are Encolsed in Curly Braces
#[2] Dictionary Items Are Contains Key : Value
#[3] Dictionary Key Need To be Immutable => (Number , String , tuple) List Not ALLOWED
#[4] Dictionary Value Can Have Any Data Types
#[5] Dictionary Key Need to be Unique
#[6] Dictionary Isn't Orderd You Access it's Element with Key
#-------------------------------------------------------------------------------------

# Dictionary

user = {
    "name" : "Yousef",
    "age"  : 24 ,
    "country": "Egypt",
    "language": ["Html", "Css" , "JS" , "Python"],
    "job"  : "Backend Dev"
}

print(user)

print(user['country']) #Egypt
 
print(user.keys()) #dict_keys(['name', 'age', 'country', 'language', 'job'])
print(user.values()) #dict_values(['Yousef', 24, 'Egypt', ['Html', 'Css', 'JS', 'Python'], 'Backend Dev'])

# Two Dimensional Dictionary 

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

print(languages)

print(languages['two']) #{'name': 'Css', 'progress': '95%'}
print(languages['two']['name']) #Css

# Dictionary len()

print(len(languages))  # 3
print(len(languages["one"]))  # 2

#Create Dictionary From Variables

frameWorkOne = {
    "name" : "ReactJs",
    "progress" : "80%"
}

frameWorkTwo = {
    "name" : "VueJs",
    "progress" : "80%"
}
frameWorkThree = {
    "name" : "Angular",
    "progress" : "80%"
}

allFrameWorks = {
    "one" : frameWorkOne,
    "Two" : frameWorkTwo,
    "Three" : frameWorkThree
}

print(allFrameWorks)  #{'one': {'name': 'ReactJs', 'progress': '80%'}, 'Two': {'name': 'VueJs', 'progress': '80%'}, 'Three': {'name': 'Angular', 'progress': '80%'}}