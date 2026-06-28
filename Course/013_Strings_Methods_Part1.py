#-------------------------
#-- Strings Methods --
#-------------------------

# strip() , zfill() , upper() , captalize(), title()

myString = "I love python" 
# print(len(myString)) # هيحسب عدد الأسترنج بالماسفات


# strip() 
a = "        I love python        " 

print(a.strip())
print(a.rstrip())
print(a.lstrip())


b= "#####I love python######"

print(b.strip("#"))
print(b.rstrip("#"))
print(b.lstrip("#"))

#zfill()

x , y, z = "1" , "11" ,"111" 

print(x.zfill(3))
print(y.zfill(3))
print(z.zfill(3))

# title()

N = "Hello my Name is yousef said and i'm 24y"
print(N.title()) # بيخلي كل اول حرف كابيتل وكمان الحرف اللي ورا الرقم كابيتل

# capitalize()

h = "Hello my Name is yousef said and i'm 24y" 
print(h.capitalize())  # بيخلي اول حرف  ف الجمله كابيتل 

# upper()
#lower()

q = "YouSef"

print(q.upper()) # بيخلي كل الحروف كابيتل

print(q.lower()) # بيخلي كل الحروف صغيره