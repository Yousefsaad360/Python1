#-------------------------
#- Ternary Conitonal Operator
# ---------------------------

country = "A"

if country == "Egypt" : print(f" The wether in {country} is 15")
elif country == "KSA" : print(f" The wether in {country} is 30")
else : print(f"Your Country {country} not in the list")


# Ternary 

#  Condition if True | if condition | else | condition if False 

movieRate = 18 
age = 16 

if movieRate > age : 
    print("This Moive not good 4U")  # Condition if True
else :
    print("This Moive is good 4U")  # condition if False 

    
print("This Moive is good 4U" if age > movieRate else "This Moive not good 4U")