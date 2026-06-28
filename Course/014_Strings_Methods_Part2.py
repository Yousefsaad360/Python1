#------------------------
#---- Strings Methods----
#------------------------

# split() , center() , count() , swapcase() , startswith() , endswith()

a = "I Love Python and PHP"

print(a.split())  #default split is => space

b = "I-Love-Python-and-PHP"
print(b.split())
print(b.split("-"))
print(b.split("-" , 3)) #['I', 'Love', 'Python', 'and-PHP']

print(b.rsplit("-" ,2))  #['I-Love-Python', 'and', 'PHP']

# center 
e = "Yousef"

print(e.center(9)) # default هيسنطره بالماسفات
print(e.center(9, "#")) # هيسنطره بالهاش

# count()

f = "I Love Python and PHP because PHP is easy"

print(f.count("PHP")) #2 بيشوف كام مره موجود الكلمه اللي ادتهاله في النص
print(f.count("PHP" , 0 , 25)) # 1 

# swapcase() => بيخلي الأسمول كابيتل والعكس

g = "I Love Python"
h = "i lOVE pYTHON"

print(g.swapcase())
print(h.swapcase())

#startswith()  , endswith() 

i = "I love python"

print(i.startswith("I")) # True
print(i.startswith("I" , 5)) # False
print(i.endswith("n")) # True

