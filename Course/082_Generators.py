#---------------------------
#--- Generators ------------
#---------------------------

# [1] Generator is A fUNCTION with "yield" Keyword Insted of "return"
# [2] IT Support Iteration and Return Genertor Iterator By Calling  "yield"
# [3] Generator Function Can Have One Or More "yield"
# [4] By Using next() It Resume From Where It Called "yield" Not From Begining
# [5] When Called. It's Not Start Automatically, IT'S Only Give You The Control
#-------------------------------------------------------------------------------

# yield => بتخليك تتحكم بعد كل قيمه طالعه تعمل بيها ايه

def myGenerator():
    yield 1
    yield 2
    yield 3
    yield 4
    
    
# print(myGenerator())    

myGen = myGenerator()

print(next(myGen))

print("Hello Yousef after 1")

print(next(myGen))
print("Hello Yousef after 2")

# print(next(myGen))
# print("Hello Yousef after 3")

# print(next(myGen))
# print("Hello Yousef after 4")
print('#' * 40)

for number in myGen :
    print(number , end=" ")  # 3 4