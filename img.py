import PIL
from PIL import Image
from tinkter.filedialog import *

file_path=askopenfilename()
img=PIL.Image.open(file_path)
myHeight,myWidth=img.size

img=img.resize((myHeight,myWidth),PIL.Image.ANTILIAS)
save_path=asksaveasfilename()
img.save(save_path+"compressed.jpg")
