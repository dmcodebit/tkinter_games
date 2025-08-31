import tkinter as tk
from PIL import Image, ImageTk
import os

# Check current working directory
print(os.getcwd())

# Create the main window
parent = tk.Tk()
parent.title("Image in Tkinter")

try:
    # Load and display an image (ensure image.png is in the same directory)
    image = Image.open('image.png')
    image = ImageTk.PhotoImage(image)

    # Create a label to display the image
    image_label = tk.Label(parent, image=image)
    image_label.pack()
except FileNotFoundError:
    print("Error: image.png not found. Please ensure it is in the same directory as the script.")
    error_label = tk.Label(parent, text="Image not found")
    error_label.pack()

# Start the Tkinter event loop
parent.mainloop()