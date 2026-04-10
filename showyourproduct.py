# from tkinter import *
# import mysql.connector
# con=mysql.connector.connect(host="localhost",user="root",passwd="1234",database="project_work")
# mycur=con.cursor()
# def get_list_of_products():
#     window=Tk()
#     window.title("SHOW PRODUCT")
#     l1=Label(window,text="SHOW PRODUCT")
#     l2=Label(window,text="product_id")
#     e1=Entry(window)
#     l3=Label(window,text="product_name")
#     e2=Entry(window)
#     l4=Label(window,text="product_price")
#     e3=Entry(window)
#     def cancel():
#         e1.delete(0,END)
#         e2.delete(0,END)
#         e3.delete(0,END)
#     def show():
#         product_id=(e1.get())
#         product_name=(e2.get())
#         product_price=(e3.get())
#         query="show product(product_id,product_name,product_price) values({},'{}',{})".format(product_id,product_name,product_price)
#         mycur.execute(query)
#         con.commit()
#     b1=Button(window,text="SHOW PRODUCTS",command=show)
#     b2=Button(window,text="cancel",command=cancel)
#     b3=Button(window,text="exit",command=window.destroy)
#     l1.grid(row=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
#     l2.grid(row=1,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
#     l3.grid(row=2,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
#     l4.grid(row=3,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
#     e1.grid(row=1,column=1,padx=10,pady=10,ipadx=5,ipady=5)
#     e2.grid(row=2,column=1,padx=10,pady=10,ipadx=5,ipady=5)
#     e3.grid(row=3,column=1,padx=10,pady=10,ipadx=5,ipady=5)
#     b1.grid(row=4,column=0,padx=10,pady=10,ipadx=5,ipady=5)
#     b2.grid(row=4,column=1,padx=10,pady=10,ipadx=5,ipady=5)
#     b3.grid(row=5,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)


from tkinter import *
from tkinter import ttk
from dbconn import *
# import mysql.connector
# con=mysql.connector.connect(host="localhost",user="root",passwd="1234",database="project_work")
# mycur=con.cursor()
def get_list_of_products():
    root=Toplevel()
    cols=("product_id","product_name","product_price")
    tree=ttk.Treeview(root,columns=cols)
    tree.column("#0",width=0,stretch=NO)
    for x in cols:
        tree.column(x,width=80,anchor=CENTER)
        tree.heading(x,text=x,anchor=CENTER)
    mycur=getTable("select * from product")
    # mycur.execute("select * from product")
    z=0
    for x in mycur:
        tree.insert(parent='',index=z,values=x)
        z+=1
    tree.pack()
    root.mainloop()
# get_list_of_products()