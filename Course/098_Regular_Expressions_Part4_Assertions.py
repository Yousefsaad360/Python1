#---------------------------------------------
#-- Regular Expressions => Assertions --
#---------------------------------------------

# ^  ==> Start of String
 
# $  ==> End of String

#------------------------------------
# Ex 1 ==> Telphone Number Logic

#  ^\d{3}-?\s?\d{4}\s\d{4}$

# =>011-3455 4564
# 012-4253 4564=>
# 016 3456 3534        ok
# 012-4253 4564        ok
# 011-3455 4564        ok



# Ex 2 ==> Email Address Logic

#  [A-z0-9\.]+@[A-z0-9]+\.[A-z]+
#  [A-z0-9\.]+@[A-z0-9]+\.(com|ru|org)


# 234#@$%$$#
# yousef@
# @yousef
# @yousef@
# yousef360@gmail.com
# yousef.123@yahoo.com
# yousef_f@mail.ru
# yousef@info.org