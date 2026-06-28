#----------------------
#-- Your Age Details---
#----------------------

myAge = int(input('What\'s Your age?').strip())

print(myAge)
print(type(myAge))

# Get Dtails of Your Age

months = myAge * 12 
weeks = months * 4 
days = myAge * 365
hours = days * 24 
minutes = hours * 60 
seconds = minutes * 60 

print(f'{months} Months')
print(f'{weeks:,} weeks')
print(f'{days:,} days')
print(f'{hours:,} hours')
print(f'{minutes:,} minutes')
print(f'{seconds:,} seconds')

























 