from PIL import Image,ImageFilter
im=Image.new('RGB',(200,200),(255,0,0))
im=im.filter(ImageFilter.BLUR)
im.save('pillow_out.png')
print('saved')