import tkinter as tk
def show_text():
    label_result.config(text=entry.get())
root = tk.Tk()
tk.Label(root, text="Enter your name:").pack()
entry = tk.Entry(root)
entry.pack()
tk.Button(root, text="Submit", command=show_text).pack()
label_result = tk.Label(root)
label_result.pack()
root.mainloop()