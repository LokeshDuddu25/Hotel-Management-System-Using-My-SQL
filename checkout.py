import mysql.connector
mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database = "Hotel"
      )
cursor = mydb.cursor()
def checkin(sql):
    cursor.execute(sql)
    result = cursor.fetchall()
    for x in result:
        print(x)
    mydb.commit()
    return result
def add(mysql,data):
    cursor.execute(mysql,data)
    mydb.commit()
def checkout(sql):
    cursor.execute(sql)
    result = cursor.fetchall()
    mydb.commit()
    return result