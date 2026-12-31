import sqlite3

def connection():
    con = sqlite3.connect(  
        "inventory.db", check_same_thread=False)
    

    if con:
        print(">>>>> Connection Established")
    else:
        print(">>>>> Connection failed")
    return con 

conn = connection()
