#---------------------------------
#--- Membership Operator ---------
#--
#--  in 
#--  not in 
#----------------------------------


#String 

name = "Yousef"

print("o" in name) #True
print("y" in name) #False  ==> Case Sensetive 
print("o" not in name) #False

print("#" * 40)


countryOne = ["Egypt" , "KSA" , "Kwait" , "Syria" , "Lebnon" , "Qatar"]
countryOneDescount = 80 

countryTwo = ["USA" , "France"]
countryTwoDescount = 40


country = input("Enter Your Country Name?")

if country in countryOne : 
    print(f"Because You Are From {country} You have a ${countryOneDescount} Descount!")

elif country in countryTwo : 
    print(f"Because You Are From {country} You have a ${countryTwoDescount} Descount!")

else : 
    print("Enter a Vaild Country Name!")    
     

