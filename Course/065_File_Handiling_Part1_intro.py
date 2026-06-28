#--------------------
#--- File Handling --
#--------------------
# "a" Append   Open File For Appending Values , Create File If Not Exists
# "r" Read     [Default Value] Open File For Read and Give Error If file is Not Exists
# "w" write    Open File For Writing, Create File If Not Exists
# "X" Create   Create File, Give Error If File Exists
#--------------------------------------------------------------------------------------

# file = open("File Name" , "Mode")


import os

# Main current work Directory
print(os.getcwd())

# Directory For The Open File
print(os.path.dirname(os.path.abspath(__file__)))

# Change Current Working Directory 

os.path.dirname(os.path.abspath(__file__))


print(os.path.abspath(__file__))

file = open(r"c:/Users/E-M-T/Documents/Python/yousef.txt")