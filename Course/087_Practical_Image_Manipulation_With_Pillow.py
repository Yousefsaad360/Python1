#----------------------------------
#-- Practical => Image Manipulation With Pillow-
#----------------------------------

from PIL import Image 

# open The Image 

myImage = Image.open(r"C:\Users\E-M-T\Documents\Python\moali.webp")

# Show Image 

myImage.show()

# my Cropped Image 
myBox = (150,150,500,500)

myNewImage = myImage.crop(myBox)

# Show The New Image
myNewImage.show()

# My Converted Mode Image 

myConverted = myImage.convert("L")
myConverted.show()