# ----------------------------------
# -- Debugging Code -- 
#-----------------------------------

my_list = [1,2,3,4,5,6]

my_dic = {"name":"Yousef" , "age":25}

for num in my_list :
    print(num)
    
    
for key , value in my_dic.items():
    print(f"{key} => {value}")
    

def say_hello(name):
    print(f"Hello {name}")
    
    
say_hello("Yousef")            