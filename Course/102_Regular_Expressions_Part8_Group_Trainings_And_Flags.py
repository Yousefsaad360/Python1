#-----------------------------------
#-- Regular Expressions => Group Trainings And Flags--
#-----------------------------------
import re
my_web = "https://www.youtube.com/watch?v=MLb7pPOEJlg&list=PLDoPjvoNmBAyE_gei5d18qkfIe-Z8mocs&index=102"
search = re.search(r"(https?)://(www)?\.?(\w+)\.(\w+)/?(.+)",my_web)
print(search)
print(search.group())
print(search.groups())

print('#' * 30)

for group in search.groups():
    print(group)
    
print('#' * 30)

print(f"Protocol => {search.group(1)}")    
print(f"sub Domain => {search.group(2)}")    
print(f"Domain Name => {search.group(3)}")    
print(f"Top level Domain => {search.group(4)}")    
print(f"Query String => {search.group(5)}")    