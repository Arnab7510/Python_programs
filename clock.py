from tkinter import *
from time import strftime 

root = Tk()
root.resizable(0,0)
root.title("Digital Clock")
root.geometry("500x150") # Use 'x' not '*'

# Header Label (Fixed spelling from 'Lable')
header = Label(root, text='Digital Clock', font='arial 20')
header.pack()

def Dclock():
    # Format the time string
    string = strftime('%H:%M:%S %p')
    mark.config(text=string)
    # Schedule the function to run again after 1000ms (1 second)
    mark.after(1000, Dclock)

# Define 'mark' outside the function so it's initialized before Dclock() runs
mark = Label(root, font=('calibri', 50, 'bold'), foreground='green')
mark.pack(anchor='center')

# Initial call to the function
Dclock()

root.mainloop()