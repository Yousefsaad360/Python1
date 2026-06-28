#----------------------------------------------------
#-- Regular Expressions => Re Module Search And FindAll--
#----------------------------------------------------
# search()  => Search  A String For A Match And Return A First Match Only
# findall() => Returns A List of All Matches and Empty List if No Match
#------------------------------------------------------------------------
# Email Pattern => [A-z0-9\.]+@[A-z0-9]+\.(com|net|org|info)
#------------------------------------------------------------------------

import re


# search()
my_search = re.search(r"[A-Z]","YousefSaid")

print(my_search)
print(my_search.group())
print(my_search.string)
print(my_search.span())

print("#" * 40)

email = re.search(r"[A-z0-9\.]+@[A-z0-9]+\.(com|net|org|info)" , "Yousef@re.com")
print(email)

print("#" * 40)

# finaall()

email_input = input("Write Your Email :").strip()
is_email = re.findall(r"[A-z0-9\.]+@[A-z0-9]+\.com|net|org|info" , email_input)
empty_list = []
if is_email != []:
    empty_list.append(is_email)
    print("Email Added Successfully")
else :
    print("Invaild Email")
    
for email in empty_list:
    print(email)
    
            






