#----------------------------
#---- Lists Methods--
#----------------------------

# clear() , copy() , count() , index() , insert() , pop()

a = [1,2,3,4]

a.clear()

print(a) # [] 

# copy 

b = [1,2,3,4]

c = b.copy()

print(b) #[1, 2, 3, 4]
print(c) #[1, 2, 3, 4]

b.append(5)

print(b) #[1, 2, 3, 4,5]
print(c) ##[1, 2, 3, 4]

# count 

x = [1,2,4,5,1,6,1,1,3,1]

print(x.count(1)) #5


# index

e = ["Yousef" , "Kamal" , "Seleem" , "Aml" , "Ahmed"]

print(e.index("Aml")) #3


#insert()

v = [1,2,4,5,6,7,8]

v.insert(0 , "Yousef")

print(v) #['Yousef', 1, 2, 4, 5, 6, 7, 8]

v.insert(-1 ,"Test")
print(v) #['Yousef', 1, 2, 4, 5, 6, 7, 'Test', 8]

# pop()

g = [1,2,3,4,5,"A" ,"B"]

print(g.pop(2)) # 3 

