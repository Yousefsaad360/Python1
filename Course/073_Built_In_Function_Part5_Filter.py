#------------------------------------------
#--- Built In Function => Filter -------------
#------------------------------------------

# [1] Filter Take A Function + Iterator
# [2] Filter Run A Function On Every ELement
# [3] The Function Can Be Pre-Defined Function Or Lambda Function
# [4] Filter Out All Elements For Which The Function Return True
# [5] The Function Need To Return Boolean Value
#-------------------------------------------------------------------

# Example 1 

def myNumbers(num) :
    return num > 10 


numbers = [1,9,19,29,30,60]

# myNumbersData = filter(myNumbers , numbers)

for number in filter(myNumbers , numbers) :
    print(number)

print('#' * 40)


# Example 2 

def checkName(name) :
    return name.startswith("M")


myNames = ["Malak" , "Mahmoud" , "Yousef" ,"Saad" , "Mohamed"]

for n in filter(checkName , myNames):
    print(n)
    

print('#' * 40)
    
#Exxample 3 

# def olderAges(age):
#     return age >= 18

ages = [15,17,18,60,25,35,40,5]


for age in filter(lambda age : age >=18 , ages):
    print(age)    