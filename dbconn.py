from tkinter.messagebox import showinfo
import mysql.connector
con=mysql.connector.connect(host="localhost",user="root",passwd="12345",database="productdb")
mycur=con.cursor()
def updateTable(query):
    try:
        mycur.execute(query)
        con.commit()
        showinfo(title="progress",message="successfull")
    except ValueError as e:
        print(e)
def getTable(query):
    mycur.execute(query)
    return mycur.fetchall()
def checkLogin(query):
    mycur.execute(query)
    m=mycur.fetchall()
    if(m[0][0]==0):
        return False
    else:
       return True
    
