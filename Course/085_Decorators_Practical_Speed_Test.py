#------------------------------------------------
# -- Decorators => Practical Speed Test--
#------------------------------------------------

from time import time

def myDecorator(func):
    def nestedFunc(*numbers):
        for number in numbers:
            if number < 0 :
                print("Beware One of The numbers is lower than Zero")
        func(*numbers)
    
    return nestedFunc


@myDecorator
def calc(n1,n2,n3):
    print(n1 + n2 + n3)

calc(20,-10 ,40)    
        
print('#' * 50)


def speedTest(func):
    def wrapper():
        start = time()
        func()
        end = time()
        print(f"The Speed Of Test is ==> {end - start}")
    return wrapper

@speedTest
def bigLoop():
    for num in range(1,20000):
        print(num)    
        

bigLoop()                    