import mysql.connector


class connectionDB:
    def __init__(self): 
        self.db = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="H277353",
            database="projectp2"
            )