#----------------------------------
#------ Date And Time Format ----
#---------------------------------

# the link Reference ===>  https://www.geeksforgeeks.org/python/python-strftime-function/

#----------------------------------------------------------------------------------------


import datetime

myBirthDate = datetime.datetime(2001,8,8)

print(myBirthDate)
print('#' * 50)

print(myBirthDate.strftime("%a"))
print(myBirthDate.strftime("%A"))
print(myBirthDate.strftime("%b"))
print(myBirthDate.strftime("%B"))
print(myBirthDate.strftime("%y"))
print(myBirthDate.strftime("%Y"))

print('#' * 50)

print(myBirthDate.strftime("%d %b %Y"))
print(myBirthDate.strftime("%d, %b, %Y"))
print(myBirthDate.strftime("%d - %b - %Y"))
print(myBirthDate.strftime("%d/%b/%Y"))
