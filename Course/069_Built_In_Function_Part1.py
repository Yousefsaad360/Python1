#-----------------------------------
#-- Built In Fnctions --
#-----------------------------------

# all() => لو كل عناصر الحاجه اللي بتشيك عليها ترو بترجلك ترو غير كدا بترجع فولس
# any() => لو اي عنصر من العناصر ترو بترجع ترو انما الو كل العناصر فولس بترجع فولس
# bin() => بتحول الرقم الي باينري للغه اللي بيفهمها الكومبيوتر
# id()  => بيجبلك رقم العنصر في مكان التخزين




x = [1,2,3,4,0]

if all(x) :
    print("There all is true")
else:
    print("at least one element is False")    
    
print('#' * 40)    
    
a = ["",0,[],(),0]

if any(a) :
    print("There at least one element is true")
else:
    print("all is False")      

print('#' * 39)

print(bin(100))    

print('#' * 39)

z = 1
y = 2 

print(id(z)) #140716257477752
print(id(y)) #140716257477784