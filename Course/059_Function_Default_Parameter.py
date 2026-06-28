#--------------------------------
#-- Function Default Parameters--
#--------------------------------

# default value ==> هيا قيمه بتنحط علشان لو متحطش قيمه تبقا هيا موجوده وكمان لو هتحط قيمه واحده يبقاا اخر برامتر عندك لو حطيت م الاول يبقاا كله لازم ياخد ديفلت 


def say_hallo(name , age , country = "Unknown") :
    print(f"Hello {name} Your age is {age} and Your country is {country}")



say_hallo("Yousef" , 25 , "EG")     #Hello Yousef Your age is 25 and Your country is EG
say_hallo("Ahmed" , 32 )     # Hello Ahmed Your age is 32 and Your country is Unknown