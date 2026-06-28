#-------------------------------------------
#---- Practical => Loop On Many Iterators With Zip()
#-------------------------------------------
# zip() Return A zip Object Contains All Object
# zip() Length Is The Length of Lowest Object
#--------------------------------------------

list1 = [1,2,3,4,5]
list2 = ["A","B","C","D"]
tuple1 = ("Man" , "Woman" ,"Girl" , "Child")
dict1 = {"name":"Yousef" , "Age" :25 , "Country":"Egypt" , "Skill":"Python"}

for item1 , item2 , item3 , item4 in zip(list1 , list2 , tuple1 , dict1):
    print("From list1 =>", item1)
    print("From list2 =>", item2)
    print("From tuple1 =>", item3)
    print("From dict1 Key =>", item4,"From dict1 Value",dict1[item4])
    

