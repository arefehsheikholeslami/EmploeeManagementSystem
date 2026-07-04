from itertools import count
from tkinter import *
import sqlite3
from tkinter import messagebox
from webbrowser import register


class RegisterEmploee:
    def RegisterEmp(self):
        register=Tk()
        register.title("Register")
        register.geometry("300x300")
        lblID = Label(register, text="Id")
        lblID.grid(row=4, column=0, padx=10)
        txtID = Entry(register)
        txtID.grid(row=4, column=1, pady=10)

        lblFn=Label(register,text="Firstname")
        lblFn.grid(row=0,column=0,padx=10)
        txtFn=Entry(register)
        txtFn.grid(row=0,column=1,pady=10)

        lblLn = Label(register, text="Lastname")
        lblLn.grid(row=1, column=0,padx=10)
        txtLn = Entry(register )
        txtLn.grid(row=1, column=1,pady=10)

        lblnationalcode = Label(register, text="NationalCode")
        lblnationalcode.grid(row=2, column=0,padx=10)
        txtnationalcode = Entry(register )
        txtnationalcode.grid(row=2, column=1,pady=10)

        lblage = Label(register, text="Age")
        lblage.grid(row=3, column=0,padx=10)
        txtage = Entry(register )
        txtage.grid(row=3, column=1,pady=10)


        def SubmitRegister():
            connectionstring="DB/database.db"
            with sqlite3.connect(connectionstring)as conn:
                cursor=conn.cursor()
                command="INSERT INTO Emploee VALUES(?,?,?,?,?)"
                params=(txtID.get(),txtFn.get(),txtLn.get(),txtnationalcode.get(),txtage.get())
                cursor.execute(command,params)
                commandselect="SELECT * FROM Emploee "
                cursor.execute(commandselect)
                res=cursor.fetchall()

                if len(res)>0:

                    messagebox.showinfo("Success","Successfully Registered")
                    register.destroy()

                else:

                    messagebox.showerror("Error","Failed to register user")
                    register.destroy()


        btnsubmit = Button(register,text="Submit",command=SubmitRegister)
        btnsubmit.grid(row=5,column=0,padx=10,pady=10)
        register.mainloop()
