#-----------------------------------
#-- Built In Fnctions --
#-----------------------------------

# sum()   => sum(iterable , start)
# round() => round(number , numofdigits)
# range() => range(start,end,step)
# print() => 

# --------------------------------------

x = [1,19,40,80]

print(sum(x)) #140
print(sum(x,80)) #220
print(sum(x,19)) #159


print('#' * 30)


print(round(150.50)) # 150
print(round(150.51)) # 151

print(round(150.55 , 2)) # 150.55
print(round(150.556 , 2)) # 150.56

print('#' * 30)

print(list(range(0))) # []

print(list(range(0,10))) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(list(range(0,20,2))) # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

print('#' * 30)

print("Hello Yousef How Are You")

print("Hello" , "Yousef" , "How" , "Are" , "You" ,sep="|")
print("Hello" , "Yousef" , "How" , "Are" , "You" ,sep="@ ")



print("First Line" ,end="\n")
print("Second line")

print("First Line " ,end="I'm The Enter ")
print("Second line")

