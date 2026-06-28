#-------------------
#- Advanced Age Details
#----------------------

print('#' * 80)
print(" Good To see You Here To See How Much You Live! ".center(80, "#"))
print('#' * 80)


age = int(input("Please Enter Your Age").strip())

theChoice = input("Enter Your Fav Method To Calculate The Age (Months , Weeks , Days )").strip().lower()

months = age * 12
weeks = months * 4 
days = age * 365 

if theChoice == "months" or theChoice =="m" :
    print(f"You live for {months} Months.")
elif theChoice == "weeks" or theChoice =="w" :
    print(f"You live for {weeks:,} weeks.")
elif theChoice == "days" or theChoice =="d" :
    print(f"You live for {days:,} days.")
else :
    print("Enter a Valid VALUE!(months,weeks,days) or the first letter of any value")        
