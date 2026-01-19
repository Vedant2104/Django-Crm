import mysql.connector

database = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "NewPassword123",
)

cusrsorObject = database.cursor()

cusrsorObject.execute("CREATE DATABASE elderco")