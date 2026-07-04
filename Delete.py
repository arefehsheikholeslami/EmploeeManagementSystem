import sqlite3
from tkinter import *
from tkinter import messagebox


class DeleteEmployee:
    def RemoveEmp(self):
        deleteform=Tk()
        deleteform.title("Delete Employee")
        deleteform.geometry("500x500")
        lblnationalcode=Label(deleteform,text="Please enter your National Code")
        lblnationalcode.grid(row=0,column=0)
        txtnationalcode=Entry(deleteform)
        txtnationalcode.grid(row=0,column=1)

        def deleteRecord():
            with sqlite3.connect("DB/database.db") as con:
                cursor=con.cursor()
                command="delete from Emploee where nationalcode=?"
                cursor.execute(command,(txtnationalcode.get(),))

            if(cursor.rowcount>0):
                messagebox.showinfo("Success", "Employee Deleted")
                deleteform.destroy()
            else:
                messagebox.showinfo("Error", "Employee Not Found")
                deleteform.destroy()

        btnDelete= Button(deleteform,text="Delete Employee",command=deleteRecord)
        btnDelete.grid(row=1,column=0)


        deleteform.mainloop()
