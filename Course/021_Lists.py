#------------------------------------
#-- Lists--------
#--------------------
# [1] Lists Items Are Enclosed in Square Brackets
# [2] Lists Are Orderd , To Use Index TO Access Items
# [3] List Are Mutable => Add , Delete , Edit
# [4] List Items Is Not Unique
# [5] List Can Have Different Data types
#--------------------------------------

myAwesomeList = ["One" , "Two" ,3 , 10.5 ,True]

print(myAwesomeList)  #['One', 'Two', 3, 10.5, True]
print(myAwesomeList[0:3]) #['One', 'Two', 3]
print(myAwesomeList[-1]) #True
print(myAwesomeList[1]) # Two
print(myAwesomeList[-3]) # 3

print(myAwesomeList[::1])
print(myAwesomeList[::2])

myAwesomeList[0] = 1
print(myAwesomeList) #[1, 'Two', 3, 10.5, True]

myAwesomeList[0:3] = ["Yousef Saad"]
print(myAwesomeList) #['Yousef Saad', 10.5, True]
