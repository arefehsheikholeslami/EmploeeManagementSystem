from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class SearchEmp:

    def showsearch(self):

        searchform = Tk()
        searchform.title("Search Employee")
        searchform.geometry("1000x700")

        searchFrame = Frame(searchform)
        searchFrame.grid(row=0, column=0, padx=20, pady=20, sticky="n")

        lbltext = Label(searchFrame, text="Search Employee")
        lbltext.grid(row=0, column=0, columnspan=2, pady=10)

        lblfn = Label(searchFrame, text="First Name")
        lblfn.grid(row=1, column=0, pady=5)

        txtfn = Entry(searchFrame)
        txtfn.grid(row=1, column=1, pady=5)

        lblln = Label(searchFrame, text="Last Name")
        lblln.grid(row=2, column=0, pady=5)

        txtln = Entry(searchFrame)
        txtln.grid(row=2, column=1, pady=5)

        lblnationalcode = Label(searchFrame, text="National Code")
        lblnationalcode.grid(row=3, column=0, pady=5)

        txtnationalcode = Entry(searchFrame)
        txtnationalcode.grid(row=3, column=1, pady=5)

        lblage = Label(searchFrame, text="Age")
        lblage.grid(row=4, column=0, pady=5)

        txtage = Entry(searchFrame)
        txtage.grid(row=4, column=1, pady=5)


        tableFrame = Frame(searchform)
        tableFrame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        searchform.grid_columnconfigure(1, weight=1)
        searchform.grid_rowconfigure(0, weight=1)

        tree = ttk.Treeview(
            tableFrame,
            columns=("id", "firstname", "lastname", "nationalcode", "age"),
            show="headings"
        )

        tree.heading("id", text="ID")
        tree.heading("firstname", text="First Name")
        tree.heading("lastname", text="Last Name")
        tree.heading("nationalcode", text="National Code")
        tree.heading("age", text="Age")

        tree.column("id", width=60)
        tree.column("firstname", width=120)
        tree.column("lastname", width=120)
        tree.column("nationalcode", width=120)
        tree.column("age", width=60)

        tree.pack(fill=BOTH, expand=True)



        def searchcharacter():

            query = "SELECT * FROM Emploee WHERE 1=1"
            params = []

            if txtfn.get():
                query += " AND firstname LIKE ?"
                params.append(f"%{txtfn.get()}%")

            if txtln.get():
                query += " AND lastname LIKE ?"
                params.append(f"%{txtln.get()}%")

            if txtnationalcode.get():
                query += " AND nationalcode LIKE ?"
                params.append(f"%{txtnationalcode.get()}%")

            if txtage.get():
                query += " AND age LIKE ?"
                params.append(f"%{txtage.get()}%")

            connectionstring = "DB/database.db"

            with sqlite3.connect(connectionstring) as conn:
                cursor = conn.cursor()
                cursor.execute(query, params)
                results = cursor.fetchall()
            for item in tree.get_children():
                tree.delete(item)
            if len(results) > 0:
                for row in results:
                    tree.insert("", END, values=row)
            else:
                messagebox.showinfo("Search", "No records found")

        btnsearch = Button(
            searchFrame,
            text="Search",
            width=20,
            command=searchcharacter
        )

        btnsearch.grid(row=5, column=0, columnspan=2, pady=15)

        searchform.mainloop()