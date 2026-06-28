#-----------------------------
#--- String Methods-----
#----------------------------

# replace(Old Value , New Value , Count) , join(Iterable)


a = " Hello 1 1 1 three 1 "

print(a.replace("1" , "One")) 
print(a.replace("1" , "One" , 2)) 
print(a.replace("1" , "One" , 1)) 


myList = ["Yousef" , "Said" , "Yousef"]

print("-".join(myList))
print(" ".join(myList))
print(",".join(myList))