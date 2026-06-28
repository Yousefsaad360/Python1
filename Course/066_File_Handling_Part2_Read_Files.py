# ----------------------------------------------
# -- File Handling ,, Read Only ----------------
#-----------------------------------------------


myFile = open(r"c:/Users/E-M-T/Documents/Python/yousef.txt" , "r")

print(myFile)  # File Data Object 

print(myFile.name)
print(myFile.mode)
print(myFile.encoding)


print('#' * 50)

# print(myFile.read())
# print(myFile.read(5))


# print(myFile.readline())
# print(myFile.readline(5))


# print(myFile.readlines())
# print(myFile.readlines(40))
# print(type(myFile.readlines()))

for line in myFile :
    print(line)
    
    if line.startswith("05") :
        break