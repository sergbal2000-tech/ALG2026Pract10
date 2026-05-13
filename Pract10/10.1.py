from PIL import Image

img = Image.open("cat.jpg")
crop = img.crop((0, 0, img.width, img.height - 150))
crop.save("crop_cat.jpg")
