#--------------------------------
#-- Function Packing , Unpacking Arguments *Args--
#--------------------------------


print(1,2,3,4) # 1 2 3 4

myList = [1,2,3,4]

print(myList) # [1, 2, 3, 4]
print(*myList)  # 1 2 3 4


print('#' * 40)

def say_hello(*peoples) :
    
    for name in peoples :
        print(f"Hello {name}")
        
        
say_hello("Yousef" , "Ahmed" ,"Mo" , "Sayed")    


print('#' * 40)


def person_skill(name,*skills):
    print(f"Hello {name } Your skills is : ")
    for skill in skills :
        print(f"{skill}")  
        

person_skill("yousef" , "Html" , "css" , "python")          