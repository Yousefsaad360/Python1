#------------------------------------------
#--- Built In Function => Map -------------
#------------------------------------------

# [1] Map Take A Function + Iterator
# [2] Map Called Map Because It Map the Function On Every ELement
# [3] The Function Can Be Pre-Defined Function Or Lambda Function
#-------------------------------------------------------------------


# Use Map With Predefiend Function


def format_text(text):
    return f" - {text.strip().capitalize()} - "


myList = ["Yousef" , "Said" , "Elsayed"]

# myFormatedDate = map(format_text , myList)

for name in map(format_text , myList) :
    print(name)
    
print('#' * 50)



for persona in map(lambda text : f" - {text.strip().capitalize()} - "  , myList):
    print(persona)    
    