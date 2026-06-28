#------------------------------
#-- Boolean Operators--------
#-----------------------------
# and  = > لازم كل الشروط ترو
# or  = > شرط واحد بس يبقاا ترو 
# not = > بتنفي الجمله لو ترو بتبقا فولس والعكس
#-----------------------------

age = 24 
country = "Egypt"
rank = 100


# and

print(age > 16 and country == "Egypt" and rank > 50) # True 
print(age > 16 and country == "KSA" and rank > 50) # False
print(age > 16 and country == "KSA" and rank > 200) # False

print('=' * 30)

# or

print(age > 16 or country == "Egypt" or rank > 50) # True 
print(age > 16 or country == "KSA" or rank > 200) # True 
print(age > 30 or country == "KSA" or rank > 200) # False 

# not 

print(not 100 > 50 ) # false 

