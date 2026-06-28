#------------------------
#-- Set Methods ----
#----------------------

# clear() , union() , add() , copy(),  update() , remove() , discard() , pop()

#clear()

a = {1,2,3}
print(a.clear()) #None


# union()

b = {1,2,3}
c = {4,5,6}
x = {"Yousef" , "Said"}

d = b.union(c,x)

print(d)


# add()

e = {1,2,3,4}

e.add(6)
e.add(5)

print(e)

#copy()   shallow copy not deep 

f = {1,2,3,4}

g = f.copy()

print(f) 
print(g)

f.add(6)

print(f) 
print(g)

# update 

h = {1,2,3,4}
j = {100,200}

h.update(["html" , "css"])
h.update(j)

print(h)

# remove()

k = {1,2,3,4}

k.remove(2)

print(k)

# k.remove(100) # error not enclauded



# discard() 

l = {1,2,3,4}

l.discard(2)
l.discard(100) # not error 

print(l)


v = {1,2,3,True,"Yousef" ,100.5,500 }

print(v.pop())
