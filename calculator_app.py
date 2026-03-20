from tkinter import *

# Create window
root = Tk()
root.title("Calculator App")
root.geometry("400x500")

# Entry box
entry = Entry(root, width=25, borderwidth=5, font=("Arial", 18))
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

def click(num):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, str(current) + str(num))

def clear():
    entry.delete(0, END)

def add():
    global num1
    num1 = float(entry.get())
    global op
    op = "+"
    entry.delete(0, END)

def subtract():
    global num1
    num1 = float(entry.get())
    global op
    op = "-"
    entry.delete(0, END)

def multiply():
    global num1
    num1 = float(entry.get())
    global op
    op = "*"
    entry.delete(0, END)

def divide():
    global num1
    num1 = float(entry.get())
    global op
    op = "/"
    entry.delete(0, END)

def equal():
    num2 = float(entry.get())
    entry.delete(0, END)

    if op == "+":
        entry.insert(0, num1 + num2)
    elif op == "-":
        entry.insert(0, num1 - num2)
    elif op == "*":
        entry.insert(0, num1 * num2)
    elif op == "/":
        entry.insert(0, num1 / num2)

# Buttons
Button(root,text="1",width=5,height=2,command=lambda:click(1)).grid(row=1,column=0)
Button(root,text="2",width=5,height=2,command=lambda:click(2)).grid(row=1,column=1)
Button(root,text="3",width=5,height=2,command=lambda:click(3)).grid(row=1,column=2)

Button(root,text="4",width=5,height=2,command=lambda:click(4)).grid(row=2,column=0)
Button(root,text="5",width=5,height=2,command=lambda:click(5)).grid(row=2,column=1)
Button(root,text="6",width=5,height=2,command=lambda:click(6)).grid(row=2,column=2)

Button(root,text="7",width=5,height=2,command=lambda:click(7)).grid(row=3,column=0)
Button(root,text="8",width=5,height=2,command=lambda:click(8)).grid(row=3,column=1)
Button(root,text="9",width=5,height=2,command=lambda:click(9)).grid(row=3,column=2)

Button(root,text="0",width=5,height=2,command=lambda:click(0)).grid(row=4,column=1)

Button(root,text="+",width=5,height=2,command=add).grid(row=1,column=3)
Button(root,text="-",width=5,height=2,command=subtract).grid(row=2,column=3)
Button(root,text="*",width=5,height=2,command=multiply).grid(row=3,column=3)
Button(root,text="/",width=5,height=2,command=divide).grid(row=4,column=3)

Button(root,text="=",width=12,height=2,command=equal).grid(row=5,column=3,columnspan=2)
Button(root,text="C",width=12,height=2,command=clear).grid(row=5,column=0,columnspan=2)

root.mainloop()