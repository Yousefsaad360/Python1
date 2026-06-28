#------------------------------------------------
#--        Exceptions Handling         --
#--  Try | Except  | Else | Finally    --
#------------------------------------------------

the_file = None 
the_tries = 5 

while the_tries > 0 : 
    try :
        print("please Enter the File Absolute Path")
        print(r"Ex Path C:\Users\E-M-T\Documents\path\Exctention")
        print(f" You Have {the_tries} tries left!")
        
        
        file_Name = input("Enter The File path : ").strip()
        the_file = open(file_Name , "r")
        print(the_file.read())
        
        break
    
    except FileNotFoundError :
        print("Wrong Path Enter A Vaild File Path!")
        the_tries -= 1 
    except :
        print("Error Happens")
        
    finally : 
        if the_file is not None :
            the_file.close()
            print("Colsed The File")
else:
    print("print all Tries is done Please Try letter.")                    
         