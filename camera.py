import os
import datetime

# create filename: camera_image_YYYYMMDD_HHMMSS.jpg
name = datetime.datetime.now().strftime("camera_image_%Y%m%d_%H%M%S.jpg")

cmd = f"gphoto2 --capture-image-and-download --filename {name}"
os.system(cmd)