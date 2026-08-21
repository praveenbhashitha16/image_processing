import sys
import os
from PIL import Image

# grab first and second argument
image_folder = sys.argv[1]
output_folder = sys.argv[2]

# print(image_folder,output_folder)
if not os.path.exists(output_folder):
    os.makedirs(output_folder)


# check is new/exists,if not create it

# loop through pokedex
# convert image to png
# save to the new folder

