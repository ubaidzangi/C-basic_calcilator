

from tkinter import *
from math import factorial

def click(event):
    current = str(entry.get())
    text = event.widget.cget("text")
    
    
    if text == "=":
        try:
            result = eval(current)
            entry.delete(0, END)

            entry.insert(END, str(result))
        except Exception:
            entry.delete(0, END)
            entry.insert(END, "Error")
    
    elif text=="H":
        current.set("Calculator by CodeWithZangi.")
        entry.update()
        

    elif text == "F":
        try:
            value=int(current)
            if value < 0:
                 entry.delete(0, END)
                 entry.insert(END, "Invalid Input!")
                
            else:
                 result = factorial(value)
                 entry.delete(0, END)
                 entry.insert(END, str(result))
                 
        except ValueError:
             entry.delete(0, END)
             entry.insert(END, "Invalid Input!")
             
             
            
    elif text == "C":
        entry.delete(0, END)
    elif text == "D":
        entry.delete(len(current)-1)

        
    else:
        entry.insert(END, text)


# GUI Setup
root = Tk()
root.title("Basic Calculator")
root.geometry("330x555")
root.minsize(330,555)
root.maxsize(330,555)
root.title("CodeWithZangi..")

entry = Entry(root, font="Arial 20", borderwidth=5, relief="sunken", justify="left")
entry.pack(fill=BOTH, ipadx=8, ipady=15, padx=10, pady=10)

button_frame = Frame(root)
button_frame.pack()


buttons = [
    ["D","C","=","ANS"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["00", "0", ".", "+"],
    ["F","H","L","%"],
    
]

for row in buttons:
    frame = Frame(button_frame,bg="green")
    frame.pack( fill="both")
    for char in row:
        btn = Button(frame, text=char, font="Arial 18", height=2, width=5)
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)
        btn.bind("<Button-1>", click)

root.mainloop()
