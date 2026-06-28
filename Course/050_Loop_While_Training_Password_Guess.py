#---------------------------------
#--- Loop => While Training ------
#--- Simple Password Guess  ------
#---------------------------------

tries = 3 

mainPass = "Yousef@123"

userInputPassword = input("Enter Your Password : ")

while mainPass != userInputPassword :
    tries -= 1 
    userInputPassword = input(f"Enter Your Password , {"last" if tries == 0 else tries } chance left")
    if tries == 0 :
        print("All Tries end")
        
        break
        print("Willnot print")
else : 
    print("Password is Correct")
