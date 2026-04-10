from tkinter import *
from connect1 import *
from dbconn import *
from tkinter.messagebox import showerror
# import mysql.connector
# con=mysql.connector.connect(host="localhost",user="root",passwd="1234",database="productdb")
mycur=con.cursor()
window=Tk()
window.title("login")
l=Label(window,text="login")
l.grid(row=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
def details():
    x=(e1.get())
    y=(e2.get())
    query=f"select count(*) from login where username='{x}' and password='{y}'"
    if(checkLogin(query)):
        getlogin()
    # mycur.execute(query)
    # z=mycur.fetchall()
    # if (z[0][0]==1):
    #     z=getlogin()
    #     return z
    else:
        showerror(title="ERROR",message="INCORRECT username or pasword")
def cancel():
    e1.delete(0,END)
    e2.delete(0,END)
l1=Label(window,text="enter username")
l1.grid(row=1,column=0,padx=10,pady=10,ipadx=5,ipady=5)
e1=Entry(window)
e1.grid(row=1,column=1,padx=10,pady=10,ipadx=5,ipady=5)
l2=Label(window,text="enter password")
l2.grid(row=2,column=0,padx=10,pady=10,ipadx=5,ipady=5)
e2=Entry(window,show="*")
e2.grid(row=2,column=1,padx=10,pady=10,ipadx=5,ipady=5)
b1=Button(window,text="login",command=details)
b1.grid(row=5,column=0,padx=10,pady=10,ipadx=5,ipady=5)
b2=Button(window,text="cancel",command=cancel)
b2.grid(row=5,column=1,padx=10,pady=10,ipadx=5,ipady=5)
b3=Button(window,text="exit",command=window.destroy)
b3.grid(row=6,columnspan=4)
window.mainloop()