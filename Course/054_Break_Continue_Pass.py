#---------------------------------------
#--- Break , Continue , Pass -----------
#---------------------------------------

myNumbers = [1,2,3,5,7,9,11,13,15,17,19]


# Continue =>>> بيوقف الاتريشن اللي شغاله ويكمل اللي بعدها 
for num in myNumbers :
    if num == 13 :
        continue
    
    print(num)
    
print('#' * 50)    


# break  =>>>>>>> بتوقف اللوب عندها   
for num in myNumbers :
    if num == 13 :
        break
    
    print(num)
    
print('#' * 50)    
 

# pass =>>>>>> بتمشي الدنيا 
for num in myNumbers :
    if num == 13 :
        pass
    
    print(num)
    