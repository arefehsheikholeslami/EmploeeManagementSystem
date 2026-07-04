from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class UpdateEmploee:

    def UpdateEmp(self):

        updateform = Tk()
        updateform.title("Update Employee")
        updateform.geometry("1300x500")

        inputFrame = Frame(updateform)
        inputFrame.grid(row=0, column=0, padx=20, pady=20)
        Label(inputFrame, text="Id").grid(row=0, column=0, pady=5)
        txtID = Entry(inputFrame)
        txtID.grid(row=0, column=1)

        Label(inputFrame, text="Firstname").grid(row=1, column=0, pady=5)
        txtFn = Entry(inputFrame)
        txtFn.grid(row=1, column=1)

        Label(inputFrame, text="Lastname").grid(row=2, column=0, pady=5)
        txtLn = Entry(inputFrame)
        txtLn.grid(row=2, column=1)

        Label(inputFrame, text="NationalCode").grid(row=3, column=0, pady=5)
        txtNational = Entry(inputFrame)
        txtNational.grid(row=3, column=1)

        Label(inputFrame, text="Age").grid(row=4, column=0, pady=5)
        txtAge = Entry(inputFrame)
        txtAge.grid(row=4, column=1)


        tableFrame = Frame(updateform)
        tableFrame.grid(row=0, column=1, padx=20, pady=20)
        tree=ttk.Treeview(tableFrame,
                          columns=("Id", "Firstname", "Lastname", "NationalCode", "Age"),
                          show="headings")
        tree.heading("Id", text="Id")
        tree.heading("Firstname", text="Firstname")
        tree.heading("Lastname", text="Lastname")
        tree.heading("NationalCode", text="NationalCode")
        tree.heading("Age", text="Age")

        tree.column("Id", width=200)
        tree.column("Firstname", width=200)
        tree.column("Lastname", width=200)
        tree.column("NationalCode", width=200)
        tree.column("Age", width=200)
        tree.pack(fill="both", expand="yes")

        def LoadData():

            for item in tree.get_children():
                tree.delete(item)

            with sqlite3.connect("DB/database.db") as con:

                cursor = con.cursor()

                cursor.execute("SELECT * FROM Emploee")

                rows = cursor.fetchall()

                for row in rows:
                    tree.insert("", END, values=row)

        LoadData()


        def SelectRecord(event):

            selected = tree.focus()

            values = tree.item(selected, "values")

            if values:
                txtID.delete(0, END)
                txtFn.delete(0, END)
                txtLn.delete(0, END)
                txtNational.delete(0, END)
                txtAge.delete(0, END)

                txtID.insert(0, values[0])
                txtFn.insert(0, values[1])
                txtLn.insert(0, values[2])
                txtNational.insert(0, values[3])
                txtAge.insert(0, values[4])

        tree.bind("<<TreeviewSelect>>", SelectRecord)

        def UpdateEmployee():

            with sqlite3.connect("DB/database.db") as con:

                cursor = con.cursor()

                command = """
                       UPDATE Emploee
                       SET firstname=?,
                           lastname=?,
                           age=?
                       WHERE nationalcode=?
                       """

                params = (
                    txtFn.get(),
                    txtLn.get(),
                    txtAge.get(),
                    txtNational.get()
                )

                cursor.execute(command, params)

                con.commit()

                if cursor.rowcount > 0:

                    messagebox.showinfo("Success", "Employee Updated")

                    LoadData()

                else:

                    messagebox.showerror("Error", "Employee Not Found")

        btnUpdate = Button(
            inputFrame,
            text="Update Employee",
            width=20,
            command=UpdateEmployee
        )

        btnUpdate.grid(row=5, column=0, columnspan=2, pady=20)
        updateform.mainloop()