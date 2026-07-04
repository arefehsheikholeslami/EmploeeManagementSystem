from tkinter import *
import tkinter.messagebox
from tkinter import messagebox
import sqlite3
from Menu import MenuClass



Loginform=Tk()

Loginform.title("Login")
Loginform.geometry("300x200")

lblUname=Label(Loginform,text="Username")
lblUname.grid(row=0,column=1, padx=10)
txtUname=Entry(Loginform)
txtUname.grid(row=0,column=2,pady=10)
lblpass=Label(Loginform,text="Password",pady=10)
lblpass.grid(row=1,column=1,pady=10)
txtpass=Entry(Loginform)
txtpass.grid(row=1,column=2,pady=10)

def check():
    params=txtUname.get(),txtpass.get()

    connectionstring="DB/database.db"
    with sqlite3.connect(connectionstring) as conn:
        cursor=conn.cursor()
        command="SELECT * from Login where Username=? and Password=?"
        cursor.execute(command,params)
        result=cursor.fetchall()
    if len(result)>0:
        messagebox.showinfo(message="Logged in")
        Loginform.destroy()
        menuform=MenuClass()
        menuform.Runform()

    else:
        messagebox.showinfo(message="try again")

btn=Button(Loginform,text="Submit",command=check)
btn.grid(row=4,column=1,pady=10)
Loginform.mainloop()