import sqlite3
from sqlite3 import Error

class DBConnection:
    def __init__(self,db_file):
        self.db_file=db_file
        self.connection=None

    def connect(self):   
        """connection to the database"""
        try:
            self.connection=sqlite3.connect(self.db_file)
            # self.connection.execute("PRAGMA foregin_keys=ON;")
            print("connected!!!!")
            return self.connection
        except sqlite3.Error as e:
            print(f"Database Error:{e}")    

    def close(self):
        try:
            if self.connection:
                self.connection.close()
                print("connection closed!!!")
        except  sqlite3.Error as e:
            print(f"Database Error:{e}")    
                   

db=DBConnection("library.db")    
db.connect()      
db.close()         


