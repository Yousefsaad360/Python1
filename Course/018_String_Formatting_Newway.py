#------------------
#--- String Formatting Newway---------
#-------------------------------------

name = "Yousef"
age = 24
rank = 1

print("My Name is" + name) 
# print("My Name is" + name + "and my age is" + age)  # Type Error

print("My Name is {:s} , my age is {:d} and my rank is {:d} ".format(name,age,rank) )

# %s => string 
# %d => digital number
# %f => Float number

# Control Floating Nmber 

myNumber = 10 

print("My Number is : {:d}".format(myNumber)) # 10
print("My Number is : {:f}".format(myNumber)) # 10.000000
print("My Number is : {:.2f}".format(myNumber)) # 10.00

#Truncate String

myLongString = "Hello Peoples My Name is Yousef Saad"
print("Message is {:s}" .format(myLongString))
print("Message is {:.5s}" .format(myLongString))

#FormatMoney

myMoney = 100500360

print("My Bank Account Balance is {:d} " .format(myMoney))
print("My Bank Account Balance is {:_d} " .format(myMoney))
print("My Bank Account Balance is {:,d} " .format(myMoney))
# print("My Bank Account Balance is {:&d} " .format(myMoney)) # Wrong


# ReArrange Items

a,b,c = "One" , "Two" , "Three"

print(" Hello {} {} {}".format(a,b,c)) # Hello One Two Three

print(" Hello {1} {2} {0}".format(a,b,c)) #  Hello Two Three One
print(" Hello {2} {0} {1}".format(a,b,c)) #  Hello Three One Two


x,y,z = 10 ,20 ,30


print(" Hello {} {} {}".format(x,y,z)) 

print(" Hello {1:d} {2:d} {0:d}".format(x,y,z)) 
print(" Hello {2:f} {0:.2f} {1:.4f}".format(x,y,z)) 

#Format in Version 3.6+ 

myName = "Yousef" 
l = "Python"
ag = 24 

print(f"Hello My Name is {myName} I'm learning {l} right Now {ag}Y")

### website PyFormat ##########
