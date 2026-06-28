#----------------------
#-- Email Slice Partical
#-----------------------

theName = input('What\'s Your Name? ').strip().capitalize()
theEmail = input('What\'s Your Email? ').strip()

userName = theEmail[:theEmail.index("@")]
theWebsite = theEmail[theEmail.index("@") +1 :]

print(f'Your Name is {theName} and Your Email is {theEmail} \nYour User Name is {userName} \nand your website is {theWebsite}')

