#-------------------------------------------
#-- Decorators => Function With Parameters -
#-------------------------------------------

def myDecorator(func):
    def nestedFunc(num1 , num2):
        if num1 < 0 or num2 < 0 :
            print("Beware One of the Numbers is lower Than Zero!")
            func(num1,num2)
    
    
    return nestedFunc    



def myDecoratorTwo(func):
    def nestedFunc(num1 , num2):
        print("Hello From Decoratoe Two")
        func(num1,num2)
    
    
    return nestedFunc   





@myDecorator
@myDecoratorTwo
def sum(n1,n2):
    print(n1 + n2)
    
    
sum(-8,50)    