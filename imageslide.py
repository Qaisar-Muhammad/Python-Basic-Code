# from itertools import cycle
# from PIL import Image,ImageTK
# import time
# import tkinter as tk

# root=tk.Tk()
# root.title("image slide show viewer")
# image_path=[
#     r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\FB_IMG_1717935254204.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\IMG_20240622_164817_526.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\ce3b861439f5d7d7519ba6dd5984bb1d.jpg",
#     r"C:\Users\Infra\Desktop\All pictures\FB_IMG_1717935254204.jpg",

# ]
# image_size=(1080,1080)
# images=[image.open(path).resize(image_size) for path in image_path]
# photo_images=[image.Tk.photoimage(img) for img in images]
# label=tk.Label(root)
# label.pack()

# def update_images():
#     for photo_image in photo_images:
#         label.config(image=photo_image)
#         label.update()
#         time.sleep(3)

# slideshow=cycle(photo_images)

# def start_slidshow():
#     for _  in range(len(image_path)):

#         update_images()

# play_button=tk.Button(root ,text='play slidshow',command='start slideshow')
# play_button.Pack()

# root.mainloop()



from itertools import cycle
from PIL import Image, ImageTk
import time
import tkinter as tk

root = tk.Tk()
root.title("Image Slideshow Viewer")

image_path = [
    r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
    r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
    r"C:\Users\Infra\Desktop\All pictures\FB_IMG_1717935254204.jpg",
    r"C:\Users\Infra\Desktop\All pictures\IMG_20240622_164817_526.jpg",
    r"C:\Users\Infra\Desktop\All pictures\1695955053003.jpg",
    r"C:\Users\Infra\Desktop\All pictures\ce3b861439f5d7d7519ba6dd5984bb1d.jpg",
    r"C:\Users\Infra\Desktop\All pictures\FB_IMG_1717935254204.jpg",
]

image_size = (144, 144)
images = [Image.open(path).resize(image_size) for path in image_path]
photo_images = [ImageTk.PhotoImage(img) for img in images]
slideshow = cycle(photo_images)

label = tk.Label(root)
label.pack()

def update_images():
    photo_image = next(slideshow)
    label.config(image=photo_image)
    root.after(3000, update_images)  # Waits 3 seconds and updates again

def start_slidshow():
    update_images()

play_button = tk.Button(root, text='Play Slideshow', command=start_slidshow)
play_button.pack()

root.mainloop()

