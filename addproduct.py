from tkinter import *
from dbconn import *
from tkinter.messagebox import showerror,showinfo
# import mysql.connector
# con=mysql.connector.connect(host="localhost",user="root",passwd="1234",database="project_work")
# mycur=con.cursor()
def add_products():
    window=Toplevel()
    window.title("ADD PRODUCTS")
    l1=Label(window,text="ADD PRODUCT")
    l2=Label(window,text="product_id")
    e1=Entry(window)
    l3=Label(window,text="product_name")
    e2=Entry(window)
    l4=Label(window,text="product_price")
    e3=Entry(window)
    def cancel():
        e1.delete(0,END)
        e2.delete(0,END)
        e3.delete(0,END)
    def add():
        try:
            product_id=int(e1.get())
            product_name=(e2.get())
            product_price=int(e3.get())
            # updateTable(query)
            query=f"select count(*) from product where product_id={product_id}"
            try:
                if(not checkLogin(query)):
                    query="insert into product(product_id,product_name,product_price) values({},'{}',{})".format(product_id,product_name,product_price)
                    # updateTable(query)
                    mycur.execute(query)
                    con.commit()
                    showinfo(title="congrats",message="successfull")
                else:
                    showerror(title="ERROR",message="Product id already avaiable")    
            except ValueError as e:
                showerror(title="ERROR",message="please enter some integer")
        except mysql.connector.errors.IntegrityError as a:
            showerror(title="error",message="duplicate entry")
    b1=Button(window,text="ADD PRODUCTS",command=add)
    b2=Button(window,text="cancel",command=cancel)
    b3=Button(window,text="exit",command=window.destroy)
    l1.grid(row=0,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)
    l2.grid(row=1,column=0,padx=10,pady=10,ipadx=5,ipady=5)
    l3.grid(row=2,column=0,padx=10,pady=10,ipadx=5,ipady=5)
    l4.grid(row=3,column=0,padx=10,pady=10,ipadx=5,ipady=5)
    e1.grid(row=1,column=1,padx=10,pady=10,ipadx=5,ipady=5)
    e2.grid(row=2,column=1,padx=10,pady=10,ipadx=5,ipady=5)
    e3.grid(row=3,column=1,padx=10,pady=10,ipadx=5,ipady=5)
    b1.grid(row=4,column=0,padx=10,pady=10,ipadx=5,ipady=5)
    b2.grid(row=4,column=1,padx=10,pady=10,ipadx=5,ipady=5)
    b3.grid(row=5,columnspan=2,padx=10,pady=10,ipadx=5,ipady=5)

    window.mainloop()
#     add()
#     cancel()
# add_products()