#--------------------------------------------------------
#--- Regular Expressions => Re Module Split And Sub -----
#--------------------------------------------------------
# split(Pattern , String , MaxSplit) => Return A List of Elements Splitted On Each Match
# sub(Pattern , Replace , String ,Replacecount) = > Replace Matches With What You Want
#----------------------------------------------------------------------------------------

import re 

string_one = "I Love Python Programming Lanuage"
my_split = re.split(r"\s" , string_one)
print(my_split)

print('#' * 49)

string_two = "I-Love_Python_Programming-Lanuage_and_write-a-code"

my_splittwo = re.split(r"-|_" , string_two)

print(my_splittwo)
print('#' * 49)

for counter,word in enumerate(my_splittwo ,1) :
    if len(word) == 1:
        continue
    
    print(f"Word Number {counter} => {word}")
    
