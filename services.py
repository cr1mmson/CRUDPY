from conection import connectionDB

dbC = connectionDB()
cursor = dbC.db.cursor() 


def insertProduct(codigo, descripcion, unidadDeMedida, presentacion, precio, estado, fecha):
    cursor.execute("INSERT INTO productos (codigo, descripcion, unidad_de_medida, presentacion, precio, estado, fecha) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                   (codigo, descripcion, unidadDeMedida, presentacion, precio, estado, fecha))
    dbC.db.commit()
    
    
def modifyProduct(codigo, descripcion, unidadDeMedida, presentacion, precio, estado, fecha):
    cursor.execute("UPDATE productos SET descripcion=%s, unidad_de_medida=%s, presentacion=%s, precio=%s, estado=%s, fecha=%s WHERE codigo=%s",
                   (descripcion, unidadDeMedida, presentacion, precio, estado, fecha, codigo))
    dbC.db.commit()
    
def deleteProduct(codigo):
    cursor.execute("DELETE FROM productos WHERE codigo=%s", (codigo,))
    dbC.db.commit()
    
def listProducts(codigo, fecha, descripcion):
    cursor.execute("SELECT * FROM productos WHERE codigo=%s OR fecha=%s OR descripcion=%s", (codigo, fecha, descripcion))
    return cursor.fetchall()

#cursor.execute("SELECT * FROM productos")
#print(cursor.fetchall())

#cursor.execute("INSERT INTO productos(descripcion) VALUES ('p1')")
#dbC.db.commit() 


#cursor.execute("DELETE FROM productos WHERE codigo=3")
#dbC.db.commit()

#cursor.execute("UPDATE productos SET descripcion='p2' WHERE codigo=4")
#dbC.db.commit()