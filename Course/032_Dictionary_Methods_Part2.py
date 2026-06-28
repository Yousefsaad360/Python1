#------------------------------------
#---- Dictionary Methods------------
#-----------------------------------

# setdefault() , popitem() , items() , fromkeys()

user = {"name" :"Yousef"}

print(user)
print(user.setdefault('name' , 'Ahmed'))

print(user)

print('=' * 40)

#popitem() => بيجبلك اخر عنصر متضاف 

member = {
    "name" : "Yousef" ,
    "languae" : "Arabic"
}
print(member)
member.update({"age" : 24})

print(member.popitem())

print('=' * 40)

# items => يعتبر بيعمل نسخ بس لما بيحصل تجديد بيجدد النسخ برضو مش شالو يعني

allItems = {
    "name" : "Yousef" ,
    "Country" : "Egypt"
}

view = allItems.items()

print(view)

allItems.update({"age" : 24})

print(allItems) #{'name': 'Yousef', 'Country': 'Egypt', 'age': 24}
print(view) #dict_items([('name', 'Yousef'), ('Country', 'Egypt'), ('age', 24)])

print('=' * 40)

# fromkeys()

a = ("MykeyOne" , "MykeyTwo" , "MykeyThree" )
b = "x"

print(dict.fromkeys(a,b)) #{'MykeyOne': 'x', 'MykeyTwo': 'x', 'MykeyThree': 'x'}