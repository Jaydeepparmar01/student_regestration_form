import tkinter as tk
from tkinter import messagebox as ms
import openpyxl
from openpyxl import load_workbook
root=tk.Tk()
file_path=r"C:\Users\LENOVO\Desktop\jaydeep 4th\jaydeep.xlsx"
s=load_workbook(file_path)
k=s["shishui"]
def cpt():
    name=g.get()
    email=l.get()
    phone=Z.get()
    age=p.get()
    gender=o.get()
    branch=m.get()
    if name and email and phone and age and gender and branch:
        k.append([name,email,phone,age,gender,branch])
        s.save(file_path)
        ms.showinfo('captured data','data submited sucsessfully')
    else:
        ms.showerror('error','please enter all details')
root.geometry("400x300")

root.title('student admisson form')
d=tk.Label(root, text='ENTER YOUR FULL NAME')
d.pack()
g=tk.Entry(root)
g.pack()

h=tk.Label(root, text='ENTER YOUR EMAIL')
h.pack()
l=tk.Entry(root)
l.pack()

J=tk.Label(root, text='ENTER YOUR MOBILE NOMBER')
J.pack()
Z=tk.Entry(root)
Z.pack()

a=tk.Label(root, text='ENTER YOUR AGE')
a.pack()
p=tk.Entry(root)
p.pack()

v=tk.Label(root, text='ENTER YOUR GENDER')
v.pack()
o=tk.Entry(root)
o.pack()

q=tk.Label(root, text='ENTER YOUR BRANCH')
q.pack()
m=tk.Entry(root)
m.pack()

Y=tk.Button(root,text='submit',command=cpt)
Y.pack()
root.mainloop()