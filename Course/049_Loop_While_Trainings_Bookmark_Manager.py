#--------------------------------------
#-- Loop ==> While Training -----------
#-- Simple Bookmark Manage ------------
#--------------------------------------

# Empty List To fill later
myFavWeb = []

# Max Allowed Websites
maxWeb= 5

while maxWeb > 0 :
    # Input The New Website
    webName = input("Enter Your Favorite Web app Without https://")
    #Added The Neew Website to The List
    myFavWeb.append(f"https://webName.strip().lower()")
    #Decrease One from The Fav list
    maxWeb -= 1 
    #print the add massage
    print(f"Website Add ,You Have {maxWeb} place left ")
    #print the list
    print(myFavWeb)
   
else :
    print("You didn't have anyplaces, Now complete!")    
    
# check if list not empty    
if len(myFavWeb) > 0 :
    #sort the list
    myFavWeb.sort()
    index = 0 
    print("Printing The List of The FAV websites")
    while index < len(myFavWeb):
        print(myFavWeb[index])
        index += 1   
    