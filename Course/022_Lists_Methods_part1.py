
#---------------------------
#------ Lists Methods----
#--------------------------

# append() , extend() , sort() , reverse() , remove()

myFriends = ["Yousef" , "Kamal" , "Mohamed" , "Ahmed"]

print(myFriends[3]) #Ahmed

myFriends.append("Aml")

print(myFriends) # ['Yousef', 'Kamal', 'Mohamed', 'Ahmed', 'Aml']

NewFriends = ["Mahmoud" , "Ali" , "Tawfik"]

myFriends.append(NewFriends)

print(myFriends) #['Yousef', 'Kamal', 'Mohamed', 'Ahmed', 'Aml', ['Mahmoud', 'Ali', 'Tawfik']]

print(myFriends[-1]) #['Mahmoud', 'Ali', 'Tawfik']
print(myFriends[-1][2]) # Tawfik

#extend

a = [1,2,3,4]
b = ["A" , "B" ,"C"]
c = ["One" , "Two"]

a.extend(b)
print(a) #[1, 2, 3, 4, 'A', 'B', 'C']

a.extend(c) 
print(a)  # [1, 2, 3, 4, 'A', 'B', 'C', 'One', 'Two']

#remove()
x = [1,2,3,4,"Yousef",5,6,"Yousef"]

x.remove("Yousef")

print(x) #[1, 2, 3, 4, 5, 6, 'Yousef']


# sort()

z = [1,100,-10,20,50,80] 
z.sort(reverse=False)  #reverse=False default

print(z) # [-10, 1, 20, 50, 80, 100]

z.sort(reverse=True)
print(z) #[100, 80, 50, 20, 1, -10]

i = ["A" ,"C" ,"B"]
i.sort()
print(i) #['A', 'B', 'C']


#reverse 
l = [1,2,3,4,"Yousef",5,6,"Yousef"]

l.reverse()

print(l) # ['Yousef', 6, 5, 'Yousef', 4, 3, 2, 1]
 
