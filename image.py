from PIL import Image,ImageFilter


# filtered_img = img.filter(ImageFilter.SHARPEN)
# filtered_img = img.convert('L')
# crooked = filtered_img.rotate(90)
# crooked.save("grey.png",'png')
# filtered_img.show()

# ================new one===============
# img = Image.open('pokedex\\pikachu.jpg')
# filtered_img = img.convert('L')
# crooked = filtered_img.rotate(180)
# crooked.save("grey.png",'png')
# crooked.show()

# ================new one===============
# img = Image.open('pokedex\\pikachu.jpg')
# filtered_img = img.convert('L')
# resize = filtered_img.resize((300, 300))
# resize.save("grey.png",'png')
# resize.show()

# ================new one===============
# img = Image.open('pokedex\\pikachu.jpg')
# filtered_img = img.convert('L')
# box = (200, 100, 400, 400)
# region = filtered_img.crop(box)
# region.save("grey.png",'png')
# region.show()

# ================new one===============
# img = Image.open('pokedex\\astro.jpg')
# print(img.size)
# resize =img.resize((400,400))
# resize.save("astro_resized.png",'png')
# resize.show()

# ================new one===============
img = Image.open('pokedex\\astro.jpg')
img.thumbnail((400,400))
img.save('thubnail.jpg')
img.show()
print(img.size)