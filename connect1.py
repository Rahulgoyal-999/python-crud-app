from tkinter import *
from addproduct import *
from updateproduct import *
from deleteproduct import *
from showyourproduct import *
def getlogin():
    window=Toplevel()
    window.title("PRODUCT NOTIFICATION")
    # options={'fill':'both','padx':10,'pady':10,'ipadx':5,'ipady':5}
    b1=Button(window,text="ADD PRODUCT",command=add_products)
    b2=Button(window,text="UPDATE PRODUCT",command=update_products)
    b3=Button(window,text="DELETE PRODUCT",command=delete_products)
    b4=Button(window,text="YOUR PRODUCT",command=get_list_of_products)
    b5=Button(window,text="EXIT",command=window.destroy)
    b1.pack({'fill':'both','padx':10,'pady':10,'ipadx':5,'ipady':5})
    b2.pack()
    b3.pack()
    b4.pack()
    b5.pack()
    window.mainloop()