# Tkinter Widgets

# What is Tkinter?

# Tkinter is Python’s standard GUI (Graphical User Interface) library.
# It lets us create windows, buttons, labels, textboxes, etc.
# Very useful for building desktop applications.

# Common Tkinter Widgets
from tkinter import *

# Label – Used to display text or images.
root = Tk()
root.title("Tkinter GUI")

label = Label(root, text="Hello, Tkinter!", font=("Arial", 16))
label.pack()

# Button – To perform an action when clicked.
def on_click():
    # print("Button Clicked")
    label = Label(root, text="Hello, Tkinter!", font=("Arial", 16))
    label.pack()

button = Button(root, text="Click Me", command=on_click)
button.pack()

# Entry (Textbox) – For single-line user input.
entry = Entry(root)
entry.pack()

# Text – For multi-line text input.
text = Text(root, height=5, width=30)
text.pack()

# Checkbutton / Radiobutton – For selecting options.
var = IntVar()
check = Checkbutton(root, text="Accept Terms", variable=var)
# print("Checked status:", var.get())
check.pack()


def show_status():
    print("Checked status:", var.get())

btn = Button(root, text="Submit", command=show_status)
btn.pack()

# Listbox – To display a list of items.
listbox = Listbox(root)
listbox.insert(1, "Python")
listbox.insert(2, "Java")
listbox.insert(3, "C++")
listbox.pack()

# def store_selection():
#     selected = listbox.get(listbox.curselection())
#     print("Selected Language:", selected)

# btn = Button(root, text="Select", command=store_selection)
# btn.pack()



root.mainloop()