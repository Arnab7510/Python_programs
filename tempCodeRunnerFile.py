from tkinter import *
from time import strftime 

root = Tk()
root.resizable(0,0)
root.title("digital clock")
root.geometry("500x100")
header=Label(root,text='digital clock', font='arial 20')
header.pack()

def Dclock():
    string=strftime('%H :%M :%S :%p')
    mark.config(text=string)
    mark.after(1000, Dclock)

mark = Label(root,font=('calibri',50,'bold'), foreground='green')
mark.pack(anchor='center')

Dclock()
root.mainloop()
