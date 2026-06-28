#----------------------------------------------
#-- Regular Expressions => Logical Or And Escaping
#----------------------------------------------

#  |  ==> Or 
#  \  ==> Escape Special Characters
#  () ==> Seprate Groups

#-----------------------------------------------

# Ex 1 ==> Skills with different Starts

#  (\d-|\d\)|\d>)(\w+)

# 1-HTML
# 2-CSS
# 3-PYTHON

# 1)HTML
# 2)CSS
# 3)PYTHON

# 1>HTML
# 2>CSS
# 3>PYTHON



# Ex 2 ==> Telephone Number With digits in brackets

#  (\d{3}-?\s?)(\d{4}\s)(\d{4}|\(\d{4}\))

#011-4534 1233
#012 4534 (1234) 



# Ex 3 ==> Websites with Different links Name

#   (https?://)(www\.)?(\w+\.)(org|com|ru|info)


# http://www.yousef.org
# https://yousef_saad.com
# https://yousef.ru

# Hello Yousef Saad
