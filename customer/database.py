import mysql.connector

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="b1r2i3",
    database="customer_db"
)

cur = con.cursor()

print("MySQL Connected Successfully!")