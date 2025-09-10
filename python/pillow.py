from PIL import Image

import os#interact with the os

#open the image
img = Image.open("/home/fancy/Pictures")
img.show()
#IMAGE ROTATE
img = img.rotate(330)
image.show()
#flip
img = img.transpose(method=Image.flip_left_right)
Image.show()
#save

