from Register import RegisterEmploee
from List import ListEmploee
from Search import SearchEmp
from Delete import DeleteEmployee
from Update import UpdateEmploee
from tkinter import *

class MenuClass:
     def Runform(self):
         menu=Tk()
         menu.title("Menu")
         menu.geometry("300x400")



         register_img = PhotoImage(file="Image/register.png")
         list_img = PhotoImage(file="Image/list.png")
         search_img = PhotoImage(file="Image/search.png")
         delete_img = PhotoImage(file="Image/delete.png")
         update_img = PhotoImage(file="Image/update.png")


         menu.register_img = register_img
         menu.list_img = list_img
         menu.search_img = search_img
         menu.delete_img = delete_img
         menu.update_img = update_img

         def registerEmp():
             rg=RegisterEmploee()
             rg.RegisterEmp()
             menu.destroy()


         btnregister=Button(menu,compound="top",text="Register",width=120,height=120,command=registerEmp,image=register_img)
         btnregister.grid(row=1,column=1)

         def showAllEmp():
             list = ListEmploee()
             list.ListEmp()
             menu.destroy()
         btnshowlist = Button(menu,compound="top", text="List",width=120,height=120, command=showAllEmp,image=list_img)
         btnshowlist.grid(row=1, column=2)

         def searchEmp():
             search=SearchEmp()
             search.showsearch()
             menu.destroy()
         btnsearch=Button(menu,compound="top",text="Search",width=120,height=120,command=searchEmp,image=search_img)
         btnsearch.grid(row=2, column=1)

         def deleteEmp():
             delete=DeleteEmployee()
             delete.RemoveEmp()
             menu.destroy()
         btndelete=Button(menu,compound="top",text="Delete",width=120,height=120, command=deleteEmp,image=delete_img)
         btndelete.grid(row=2, column=2)

         def updateEmp():
             update=UpdateEmploee()
             update.UpdateEmp()
             menu.destroy()
         btnupdate=Button(menu,compound="top",text="Update",width=120,height=120, command=updateEmp,image=update_img)
         btnupdate.grid(row=3, column=1)

         menu.mainloop()




