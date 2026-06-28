#--------------------------
#--- Set --
#--------------------

#[1] Set Items Are Enclosed in Curly Braces
#[2] Set Items Are Not Orederd And Not Indexed
#[3] Set Indexing and slicing can't be done
#[4] Set Has Only Immutable Data Types (Numbers , String ,Tuples) List and Dict Are Not
#[5] Set Items Is Unique
#---------------------

#Not orderd And Not Indexed

mySetOne = {"Yousef" , 100 ,200 , "Saad"}

print(mySetOne) 

# print(mySetOne[0])
# print(mySetOne[0:3])

# mySetTwo = {1,2,"Yousef",[1,2,3]}
mySetThree = {1,2,"Yousef",(1,2,3)}

print(mySetThree)

mySetFour = {1,"Yousef" ,2,3,"Yousef"}

print(mySetFour)
