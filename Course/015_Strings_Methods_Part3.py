#------------------------
#--- Strings Methods--
#------------------------

# index(Substring, start , end) , find(Substring, start , end) , rjust(width , fill char) ljust(width , fill char) , splitlines() , expandtabs() , istitle() , isspace(), islower(), isidentifier() , isalpha() , isalnum()

# index(Substring, start , end) 

a = "I Love Python" 

# print(a.index("t")) #9 
# print(a.index("t" , 0 , 10)) #9 
# print(a.index("t" , 0 , 6)) # Error

#find(Substring, start , end) 

b = "I Love Python" 

print(b.find("t")) #9 
print(b.find("t" , 0 , 10)) #9 
print(b.find("t" , 0 , 6)) # -1

# rjust(width , fill char) , ljust()

c = "Yousef" 

print(c.rjust(10))
print(c.rjust(10 ,"@")) 


print(c.ljust(10))
print(c.ljust(10 ,"@")) 

#splitlines()

d = """ First line
Second line 
Third Line """ 

print(d.splitlines()) 

e = " Frist line\n Second line\n Third line "

print(e.splitlines()) 

# expandtabs

f = "Hello\t My\t Name\t is\t Yousef"

print(f)
print(f.expandtabs(2))
print(f.expandtabs(15))

# istitle() , islower() , isidentifier() , isspace() ,  isalpha() , isalnum()

g = "Yousef Saad Is 24Y"

print(g.istitle()) # True

h = "yousef saad is 24y" 

print(h.istitle()) # false

print(h.islower()) # true

j = "YousefSaad"
k = "YousefSaad100"
l = "Yousef--Saad100"

print(j.isidentifier())#true
print(k.isidentifier())#true
print(l.isidentifier())#false

n = " "
m = "" 

print(n.isspace()) #true
print(m.isspace()) #false

u = "aaaaabbbb"
z = "aaaa11111"

print(u.isalpha()) #true
print(z.isalpha()) #false

print(u.isalnum()) #true
print(z.isalnum()) #true



