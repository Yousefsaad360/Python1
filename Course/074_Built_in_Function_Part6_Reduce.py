#------------------------------------------
#--- Built In Function => Reduce -------------
#------------------------------------------

# [1] Reduce Take A Function + Iterator
# [2] Reduce Run A Function On First and second Element And Give Result
# [3] Then Run Function On Result And Third Element
# [4] Then Run Function On Result And Fourth Element and so on
# [5] Till One Element is Left and This is The Result of the Reduce
# [6] The Function Can Be Pre-Defiend Function or Lambda Function
#-------------------------------------------------------------------

from functools import reduce


def sumAll (num1,num2):
    return num1 + num2


myNumbers = [1,9,8,2,100]

mySumDate = reduce(sumAll , myNumbers)

# mySumDate = reduce(lambda num1 ,num2 : num1 + num2 , myNumbers)

print(mySumDate)

# ((((1+9)+8)+2)+100)



