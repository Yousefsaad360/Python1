#------------------
#--- String Formatting Oldway---------
#-------------------------------------

name = "Yousef"
age = 24
rank = 1

print("My Name is" + name) 
# print("My Name is" + name + "and my age is" + age)  # Type Error

print("My Name is %s , my age is %d and my rank is %d " %(name,age,rank)  )

# %s => string 
# %d => digital number
# %f => Float number

# Control Floating Nmber 

myNumber = 10 

print("My Number is : %d" % myNumber) # 10
print("My Number is : %f" % myNumber) # 10.000000
print("My Number is : %.2f" % myNumber) # 10.00
