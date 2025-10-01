import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random
import string

###  Constants

### Window size
WINDOW_HEIGHT = 350
WINDOW_WIDTH = 500

### Padding
PAD_X = 10
PAD_Y = 10

### Title label size
TITLE_LABEL_HEIGHT = 2
TITLE_LABEL_WIDTH = 20

### Input label size
INPUT_LABEL_HEIGHT = 1
INPUT_LABEL_WIDTH = 30

### Input entry size
INPUT_ENTRY_WIDTH = 30
INPUT_ENTRY_HEIGHT = 2

### Generate button size
GENERATE_BUTTON_WIDTH = 20
GENERATE_BUTTON_HEIGHT = 2

### Output entry size
OUTPUT_ENTRY_WIDTH = 30
OUTPUT_ENTRY_HEIGHT = 2


######  Functions

def CheckInputString():
    inputValue = inputEntry.get()  ### Get text from input Entry

    if len(inputValue) != 6:
        messagebox.showerror("Invalid Input", "Please enter exactly 6 digits.")
        return

    if not inputValue.isdigit():
        messagebox.showerror("Invalid Input", "Input must contain only digits (0-9).")
        return

    GenerateKey(inputValue)


def GenerateBlock5(digitsPart):
    ###Takes 3 digits, adds 2 random uppercase letters and returns 5-character block.
    letters = ''.join(random.choices(string.ascii_uppercase, k=2))
    return digitsPart + letters


def GenerateKey(inputValue):
    ###Create blocks and add them to each other
    digitsPart1 = ''.join(random.sample(inputValue[3:6], 3))
    digitsPart2 = ''.join(random.sample(inputValue[0:3], 3))

    block1 = GenerateBlock5(digitsPart1)
    block2 = GenerateBlock5(digitsPart2)

    sumNumeric = int(digitsPart1) + int(digitsPart2)
    block3 = str(sumNumeric).zfill(4)[-4:]

    finalKey = f"{block1}-{block2} {block3}"

    keyEntry.config(state="normal")
    keyEntry.delete(0, tk.END)
    keyEntry.insert(0, finalKey)
    keyEntry.config(state="readonly")


###  GUI
root = tk.Tk()
root.title("Key Generator")
root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")

### Load background image
background_image = Image.open("DarkestDungeon2Image.png") ### Nicely seen in full-window mode
background_photo = ImageTk.PhotoImage(background_image)

### Create background label
background_label = tk.Label(root, image=background_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
background_label.image = background_photo  ### Keep reference

### Create main frame over the background
mainFrame = tk.Frame(root)
mainFrame.place(relx=0.5, rely=0.5, anchor="center")

### Title label
titleLabel = tk.Label(mainFrame, text="KeyGenerator", height=TITLE_LABEL_HEIGHT, width=TITLE_LABEL_WIDTH, font=("Segoe UI", 16, "bold"))
titleLabel.pack(side=tk.TOP, pady=PAD_Y)

### Input label
inputLabel = tk.Label(mainFrame, text="Enter 6-digit InputPart:", height=INPUT_LABEL_HEIGHT, width=INPUT_LABEL_WIDTH)
inputLabel.pack(side=tk.TOP, anchor="w", padx=PAD_X, pady=PAD_Y)

### Input field
inputFrame = tk.Frame(mainFrame)
inputFrame.pack(side=tk.TOP, fill=tk.X, padx=PAD_X, pady=PAD_Y)

inputEntry = tk.Entry(inputFrame, width=INPUT_ENTRY_WIDTH, font=("Arial", 12))
inputEntry.pack(side=tk.LEFT, padx=PAD_X, ipady=INPUT_ENTRY_HEIGHT)

### Button
generateButton = tk.Button(inputFrame, text="Generate new key", width=GENERATE_BUTTON_WIDTH, height=GENERATE_BUTTON_HEIGHT, command=CheckInputString)
generateButton.pack(side=tk.RIGHT, padx=PAD_X)

### Output field for generated key
keyEntry = tk.Entry(mainFrame, width=OUTPUT_ENTRY_WIDTH, font=("Arial", 12), state="readonly")
keyEntry.pack(side=tk.TOP, padx=PAD_X, pady=PAD_Y, ipady=OUTPUT_ENTRY_HEIGHT)



###### Mainloop
root.mainloop()