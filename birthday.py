import tkinter as tk
def greet():
    resultLabel.configure(text=f'Happy Birthday AMMA',fg="gold",relief="flat")
root=tk.Tk()
root.title("Birthday wishes")
root.geometry("1000x1000")
button=tk.Button(root,text="click me",command=greet)
button.pack(pady=30)
resultLabel=tk.Label(root,text="")
resultLabel.pack(pady=100)
root.mainloop()
