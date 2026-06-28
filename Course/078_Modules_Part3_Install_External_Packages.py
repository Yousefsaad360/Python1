#----------------------------------------------
#-- Module => Install External Packages--
#----------------------------------------------

# [1] Module vs Package   ==> الباكيدج بيبقا فيه مجموعه موديولز
# [2] External Packages Downloaded From The Interner
# [3] You Can Install Packages With Python Packages Manage PIP
# [4] PIP Install The Package and Its Dependencies
#--------------------------------------------------------------------------

import termcolor 
import pyfiglet 

print(dir(termcolor))
print(dir(pyfiglet))

# print(pyfiglet.figlet_format("Yousef"))

print(termcolor.colored(pyfiglet.figlet_format("Yousef"), color= "yellow"))