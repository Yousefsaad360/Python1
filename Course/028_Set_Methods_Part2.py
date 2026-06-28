#-----------------
#--- Set Methods--
#----------------------

# difference() , difference_update() , intersection() , intersection_update() , symmetric_difference() ,  symmetric_difference_update()

a = {1,2,3,4,"x" , "y" , "Yousef"}  
b = {1,3,"y" , "Yousef" , "Said" , True}

print(a)

print(a.difference(b))  # بيجيب اللي ف سيت ومش موجود ف  باقي السيتس   a-b
print(a) 


print('=' * 40)

#difference_update() 


c = {1,2,3,4,"x" , "y" , "Yousef"}  
d = {1,3,"y" , "Yousef" , "Said" , True}

print(c)

c.difference_update(d)  # بيجيب اللي ف سيت ومش موجود ف  باقي السيتس
 
print(c) 

print('=' * 40)

# intersection()

f = {1,2,3,4,"x" , "y" , "Yousef"}  
g = {1,3,"y" , "Yousef" , "Said" , True}

print(f)

print(f.intersection(g)) # بتجيب اللي موجود ف السيت الأولي والباقي العناصر المشتركه يعني 

print(f)

print('=' * 40)

# intersection_update()

k = {1,2,3,4,"x" , "y" , "Yousef"}  
l = {1,3,"y" , "Yousef" , "Said" , True}

print(k)

k.intersection_update(l) # بتجيب اللي موجود ف السيت الأولي والباقي العناصر المشتركه يعني  k & l

print(k)

print('=' * 40)


#symmetric_difference()



x ={1,2,3,4,"x" , "y" , "Yousef"}  
y = {1,3,"y" , "Yousef" , "Said" , True}


print(x)

print(x.symmetric_difference(y)) # بيجيب اللي مش موجود في الستس اللي مش متشابه x ^ y 

print(x)


print('=' * 40)


#symmetric_difference_update()



q ={1,2,3,4,"x" , "y" , "Yousef"}  
w = {1,3,"y" , "Yousef" , "Said" , True}


print(q)

q.symmetric_difference_update(w) # بيجيب اللي مش موجود في الستس اللي مش متشابه x ^ y 

print(q)


print('=' * 40)
