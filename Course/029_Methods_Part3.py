#----------------
#-- Set Methods---
#--------------------

# issuperset() , issubset() , isdisjoint() 

#issuperset() => يكون السيت التانيه جزء من الأولي
a = {1,2,3,4}
b = {1,2,3}
c = {1,2,3,4,5}

print(a.issuperset(b)) # True 
print(a.issuperset(c)) # False

print('=' * 30)

#issubset() => يكون السيت الأولانيه هيا اللي جزء من التانيه
d = {1,2,3,4} 
f = {1,2,3}
g = {1,2,3,4,5}

print(d.issubset(f)) # False
print(d.issubset(g)) # True


print('=' * 40)
#isdisjoint() => يكون السيتس ملهمش اي علاقه ببعض ب ولا عنصر

k = {1,2,3,4}
l = {1,2,3}
m = {10,11,12}

print(k.isdisjoint(l)) # false
print(k.isdisjoint(m)) # True

print('=' * 40)

