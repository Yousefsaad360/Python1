#--------------------------------------
#--- Loop => For ----------------------
#--------------------------------------
#
# For item in iterable_object : 
#    Do something with item 
#--------------------------------------
# item Is A vairable You Create And Call Whenever You want
# item refer to the current position and will run and visit all items to the end
# iterable_object => Sequence [ list, tuples, set ,dict , string of characters , etc ...]
#----------------------------------------------------------------------------------------

myNumbers = [1,2,3,4,5,6,7,8,9]

for number in myNumbers : 
    if number % 2 == 0 :
        print(f"number {number} is Even")
    else :
        print(f"number {number} is odd")
        
else : 
    print("Done")       
    
    
name = "Yousef"

for letter in name : 
    print(f"[ {letter.upper()} ]")   