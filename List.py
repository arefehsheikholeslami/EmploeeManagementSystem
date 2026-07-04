from tkinter import *
from tkinter import ttk
import sqlite3
class ListEmploee:
    def ListEmp(self):
        listform=Tk()
        listform.title("list")
        listform.geometry("1500x500")
        tree=ttk.Treeview(listform,
                          columns=("id","firstname","lastname","nationalcode","age"),
                          show="headings",
                          )
        tree.heading("id",text="first name")
        tree.heading("firstname",text="last name")
        tree.heading("lastname",text="last name")
        tree.heading("nationalcode",text="national code")
        tree.heading("age",text="age")
        tree.pack(fill="both",expand="yes")
        connectionstring="DB/database.db"
        with sqlite3.connect(connectionstring) as conn:
            cursor=conn.cursor()
            command=("select * from Emploee")
            cursor.execute(command)
            result=cursor.fetchall()

            for row in result:
                tree.insert("",END,values=row)
        listform.mainloop()
