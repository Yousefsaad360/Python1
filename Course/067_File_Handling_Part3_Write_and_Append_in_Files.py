#--------------------------------------------------
#-- File Handling => Write and Append In File--
#--------------------------------------------------

# import os 

# print(os.path.abspath(__file__))


# myFile = open("c:/Users/E-M-T/Documents/Python/yousef.txt", "w")

# myFile.write("Hello Yousef From The Python\n")
# myFile.write("Third Line")


# myFile = open("c:/Users/E-M-T/Documents/Python/yousef.txt", "w")

# myFile.write("Hello jo\n" * 50)


# myList = ["Yousef\n" ,"Said\n" , "Elsayed\n"]
# myFile = open("c:/Users/E-M-T/Documents/Python/yousef.txt", "w")

# myFile.writelines(myList)



myFile = open("c:/Users/E-M-T/Documents/Python/yousef.txt", "a")

myFile.write("Hello Yousef From The Python\n")
myFile.write("Third Line\n")
myFile.write("Forth Line\n")
myFile.write("Forth Line\n\n\n\n")
myFile.write("kkkk Line\n")