import tkinter as tk
from tkinter import messagebox 
from tkinter import ttk 
from services import insertProduct, modifyProduct, deleteProduct, listProducts

root = tk.Tk()
frameLogin = tk.Frame(root)
frameMenu = tk.Frame(root)
frameProductoAgregar = tk.Frame(root, padx=10, pady=10)
frameProductoModificar = tk.Frame(root, padx=10, pady=10)
frameProductoEliminar = tk.Frame(root, padx=10, pady=10)
frameMenuCRUD = tk.Frame(root, padx=10, pady=10)    
frameInventario = tk.Frame(root, padx=10, pady=10)
frameLogin.pack()

root.geometry("600x800")
root.title("APP")
root.configure(bg="#525B75")
frameLogin.configure(bg="#525B75")
frameMenu.configure(bg="#525B75")
frameProductoAgregar.configure(bg="#525B75")
frameProductoModificar.configure(bg="#525B75")
frameProductoEliminar.configure(bg="#525B75")
frameMenuCRUD.configure(bg="#525B75")
frameInventario.configure(bg="#525B75")


#frame log
labelLogin = tk.Label(frameLogin, text="Login", bg="#525B75", fg="#D5DCE8")
labelLogin.pack(pady=20)

labelUser = tk.Label(frameLogin, text="User", bg="#525B75", fg="#D5DCE8")
labelUser.pack(pady=0)

entryUser = tk.Entry(frameLogin)
entryUser.pack(pady=13)

labelPass = tk.Label(frameLogin, text="Password", bg="#525B75", fg="#D5DCE8")
labelPass.pack(pady=1)

entryPass = tk.Entry(frameLogin)
entryPass.pack(pady=5)

buttonLogin = tk.Button(frameLogin, text="Login", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonLogin.pack(pady=3)

#frame menu
labelTituloFrameMenu = tk.Label(frameMenu, text="Tienda", bg="#525B75", fg="#D5DCE8")
labelTituloFrameMenu.pack(pady=20)

buttonProductos = tk.Button(frameMenu, text="Productos", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonProductos.pack(pady=3)

buttonInventario = tk.Button(frameMenu, text="Inventario", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonInventario.pack(pady=3)

#frame CRUD
labelTituloFrameProductos = tk.Label(frameMenuCRUD, text="Productos", bg="#525B75", fg="#D5DCE8")
labelTituloFrameProductos.grid(row=0, column=0, columnspan=3, pady=10)

buttonAgregar = tk.Button(frameMenuCRUD, text="Agregar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonAgregar.grid(row=1, column=0, padx=5, pady=5)

buttonModificar = tk.Button(frameMenuCRUD, text="Modificar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)  
buttonModificar.grid(row=1, column=1, padx=5, pady=5)

buttonEliminar = tk.Button(frameMenuCRUD, text="Eliminar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonEliminar.grid(row=1, column=2, padx=5, pady=5)

buttonRegresar = tk.Button(frameMenuCRUD, text="Regresar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonRegresar.grid(row=2, pady=3, column = 1)

#frame inventario
labelTituloFrameInventario = tk.Label(frameInventario, text="Inventario", bg="#525B75", fg="#D5DCE8")
labelTituloFrameInventario.grid(row=0, column=0, columnspan=3, pady=10)

labelCodigoInv = tk.Label(frameInventario, text="Codigo", bg="#525B75", fg="#D5DCE8") 
labelCodigoInv.grid(row=1, column=0, sticky="w")
entryCodigoInv = tk.Entry(frameInventario)
entryCodigoInv.grid(row=1, column=1, padx=1, pady=5, sticky="ew")

labelFechaInv = tk.Label(frameInventario, text="Fecha", bg="#525B75", fg="#D5DCE8")
labelFechaInv.grid(row=1, column=2, sticky="w")
entryFechaInv = tk.Entry(frameInventario)
entryFechaInv.grid(row=1, column=3, padx=1, pady=5, sticky="ew")

labelDescripcionInv = tk.Label(frameInventario, text="Descripcion", bg="#525B75", fg="#D5DCE8")
labelDescripcionInv.grid(row=2, column=0, sticky="w")
entryDescripcionInv = tk.Entry(frameInventario)
entryDescripcionInv.grid(row=2, column=1, padx=1, pady=5, sticky="ew")

tree = ttk.Treeview(frameInventario, columns=("Codigo", "Descripcion","Cantidad","Presentacion","Unidad de Medida","Precio","Fecha"), show="headings")
tree.heading("Codigo", text="Código")
tree.heading("Descripcion", text="Descripción")
tree.heading("Cantidad", text="Cantidad")
tree.heading("Presentacion", text="Presentación")
tree.heading("Unidad de Medida", text="Unidad de Medida")
tree.heading("Precio", text="Precio")
tree.heading("Fecha", text="Fecha")
tree.grid(row=3, column=0, columnspan=4, pady=10)

buttonBuscar = tk.Button(frameInventario, text="Buscar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonBuscar.grid(row=4, column=0, padx=5, pady=5)

buttonCancelar = tk.Button(frameInventario, text="Cancelar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonCancelar.grid(row=4, column=1, padx=5, pady=5)


#frame productosIn
labelTituloFrameProductos = tk.Label(frameProductoAgregar, text="Producto", bg="#525B75", fg="#D5DCE8")
labelTituloFrameProductos.grid(row=0, column=0, columnspan=3, pady=10)

labelCodigoAgregar = tk.Label(frameProductoAgregar, text="Codigo", bg="#525B75", fg="#D5DCE8") 
labelCodigoAgregar.grid(row=1, column=0, sticky="w") 

entryCodigoAgregar = tk.Entry(frameProductoAgregar)
entryCodigoAgregar.grid(row=1, column=1, padx=1, pady=5, sticky="ew")

labelDescripcionAgregar = tk.Label(frameProductoAgregar, text="Descripcion", bg="#525B75", fg="#D5DCE8")
labelDescripcionAgregar.grid(row=2, column=0, sticky="w")

entryDescripcionAgregar = tk.Entry(frameProductoAgregar)
entryDescripcionAgregar.grid(row=2, column=1, padx=1, pady=5, sticky="ew")

labelUnidadDMedidaAgregar = tk.Label(frameProductoAgregar, text="Unidad de Medida", bg="#525B75", fg="#D5DCE8")
labelUnidadDMedidaAgregar.grid(row=3, column=0, sticky="w")

entryUnidadDMedidaAgregar = tk.Entry(frameProductoAgregar)
entryUnidadDMedidaAgregar.grid(row=3, column=1, padx=1, pady=5, sticky="ew")

labelPresentacionAgregar = tk.Label(frameProductoAgregar, text="Presentacion", bg="#525B75", fg="#D5DCE8")
labelPresentacionAgregar.grid(row=4, column=0, sticky="w")
entryPresentacionAgregar = tk.Entry(frameProductoAgregar)
entryPresentacionAgregar.grid(row=4, column=1, padx=1, pady=5, sticky="ew")

labelPrecioAgregar = tk.Label(frameProductoAgregar, text="Precio", bg="#525B75", fg="#D5DCE8")
labelPrecioAgregar.grid(row=5, column=0, sticky="w")
entryPrecioAgregar = tk.Entry(frameProductoAgregar)
entryPrecioAgregar.grid(row=5, column=1, padx=1, pady=5, sticky="ew")

labelEstadoAgregar = tk.Label(frameProductoAgregar, text="Estado", bg="#525B75", fg="#D5DCE8")
labelEstadoAgregar.grid(row=6, column=0, sticky="w")
entryEstadoAgregar = tk.Entry(frameProductoAgregar)
entryEstadoAgregar.grid(row=6, column=1, padx=1, pady=5, sticky="ew")

labelFechaAgregar = tk.Label(frameProductoAgregar, text="Fecha", bg="#525B75", fg="#D5DCE8")
labelFechaAgregar.grid(row=7, column=0, sticky="w")
entryFechaAgregar = tk.Entry(frameProductoAgregar)
entryFechaAgregar.grid(row=7, column=1, padx=1, pady=5, sticky="ew")

buttonAceptarAgregar = tk.Button(frameProductoAgregar, text="Aceptar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonAceptarAgregar.grid(row=8, column=0, pady=10)

buttonCancelarAgregar = tk.Button(frameProductoAgregar, text="Cancelar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonCancelarAgregar.grid(row=8, column=1, pady=10)

#menu modificar
labelTituloFrameProductos = tk.Label(frameProductoModificar, text="Producto", bg="#525B75", fg="#D5DCE8")
labelTituloFrameProductos.grid(row=0, column=0, columnspan=3, pady=10)

labelCodigoModificar = tk.Label(frameProductoModificar, text="Codigo", bg="#525B75", fg="#D5DCE8") 
labelCodigoModificar.grid(row=1, column=0, sticky="w") 

entryCodigoModificar = tk.Entry(frameProductoModificar)
entryCodigoModificar.grid(row=1, column=1, padx=1, pady=5, sticky="ew")

labelDescripcionModificar = tk.Label(frameProductoModificar, text="Descripcion", bg="#525B75", fg="#D5DCE8")
labelDescripcionModificar.grid(row=2, column=0, sticky="w")

entryDescripcionModificar = tk.Entry(frameProductoModificar)
entryDescripcionModificar.grid(row=2, column=1, padx=1, pady=5, sticky="ew")

labelUnidadDMedidaModificar = tk.Label(frameProductoModificar, text="Unidad de Medida", bg="#525B75", fg="#D5DCE8")
labelUnidadDMedidaModificar.grid(row=3, column=0, sticky="w")

entryUnidadDMedidaModificar = tk.Entry(frameProductoModificar)
entryUnidadDMedidaModificar.grid(row=3, column=1, padx=1, pady=5, sticky="ew")

labelPresentacionModificar = tk.Label(frameProductoModificar, text="Presentacion", bg="#525B75", fg="#D5DCE8")
labelPresentacionModificar.grid(row=4, column=0, sticky="w")
entryPresentacionModificar = tk.Entry(frameProductoModificar)
entryPresentacionModificar.grid(row=4, column=1, padx=1, pady=5, sticky="ew")

labelPrecioModificar = tk.Label(frameProductoModificar, text="Precio", bg="#525B75", fg="#D5DCE8")
labelPrecioModificar.grid(row=5, column=0, sticky="w")
entryPrecioModificar = tk.Entry(frameProductoModificar)
entryPrecioModificar.grid(row=5, column=1, padx=1, pady=5, sticky="ew")

labelEstadoModificar = tk.Label(frameProductoModificar, text="Estado", bg="#525B75", fg="#D5DCE8")
labelEstadoModificar.grid(row=6, column=0, sticky="w")
entryEstadoModificar = tk.Entry(frameProductoModificar)
entryEstadoModificar.grid(row=6, column=1, padx=1, pady=5, sticky="ew")

labelFechaModificar = tk.Label(frameProductoModificar, text="Fecha", bg="#525B75", fg="#D5DCE8")
labelFechaModificar.grid(row=7, column=0, sticky="w")
entryFechaModificar = tk.Entry(frameProductoModificar)
entryFechaModificar.grid(row=7, column=1, padx=1, pady=5, sticky="ew")

buttonAceptarModificar = tk.Button(frameProductoModificar, text="Aceptar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonAceptarModificar.grid(row=8, column=0, pady=10)

buttonCancelarModificar = tk.Button(frameProductoModificar, text="Cancelar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonCancelarModificar.grid(row=8, column=1, pady=10)

#menu eliminar 
labelTituloFrameProductos = tk.Label(frameProductoEliminar, text="Producto", bg="#525B75", fg="#D5DCE8")
labelTituloFrameProductos.grid(row=0, column=0, columnspan=3, pady=10)

labelCodigo = tk.Label(frameProductoEliminar, text="Codigo", bg="#525B75", fg="#D5DCE8") 
labelCodigo.grid(row=1, column=0, sticky="w")

entryCodigo = tk.Entry(frameProductoEliminar)
entryCodigo.grid(row=1, column=1, padx=1, pady=5, sticky="ew")

buttonAceptarEliminar = tk.Button(frameProductoEliminar, text="Aceptar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonAceptarEliminar.grid(row=2, column=0, pady=10)

buttonCancelarEliminar = tk.Button(frameProductoEliminar, text="Cancelar", bg="#B1B8CC", relief="flat", activebackground="#AFB7CC", activeforeground="#394050", borderwidth=0, width=10)
buttonCancelarEliminar.grid(row=2, column=1, pady=10)

#login 
login = False
def on_login():
    usuario = entryUser.get()
    password = entryPass.get()
    #if usuario == "admin" and password == "1234":
    #messagebox.showinfo("Login", "Login successful") 
    frameLogin.pack_forget()
    frameMenu.pack()
    #else:   
   #     messagebox.showerror("Login", "Usuario o contraseña incorrectos")   

#menu functions
def on_productos_click():
        frameMenu.pack_forget()
        frameMenuCRUD.pack()
        
def on_inventario_click():
        frameMenu.pack_forget()
        frameInventario.pack()

#crud functions
#agregar
def onAgregar_click():
    frameMenuCRUD.pack_forget()
    frameProductoAgregar.pack()
    
def aceptarAgregar():
    try:
        codigo = int(entryCodigoAgregar.get())
        descripcion = entryDescripcionAgregar.get()
        unidadDeMedida = entryUnidadDMedidaAgregar.get()
        presentacion = entryPresentacionAgregar.get()
        precio = float(entryPrecioAgregar.get())
        estado = entryEstadoAgregar.get()
        fecha = entryFechaAgregar.get()
        
        insertProduct(codigo, descripcion, unidadDeMedida, presentacion, precio, estado, fecha)
    except Exception as e:
        messagebox.showerror("Agregar", f"Error al agregar producto: {e}")
    else:
        messagebox.showinfo("Agregar", "Producto agregado exitosamente")
        frameProductoAgregar.pack_forget()
        frameMenuCRUD.pack()

def cancelarAgregar():
    frameProductoAgregar.pack_forget()
    frameMenuCRUD.pack()

#modificar
def onModificar_click():
    frameMenuCRUD.pack_forget()
    frameProductoModificar.pack()
    
def aceptarModificar():
    try:
        codigo = int(entryCodigoModificar.get())
        descripcion = entryDescripcionModificar.get()
        unidadDeMedida = entryUnidadDMedidaModificar.get()
        presentacion = entryPresentacionModificar.get()
        precio = float(entryPrecioModificar.get())
        estado = entryEstadoModificar.get()
        fecha = entryFechaModificar.get()
        modifyProduct(codigo, descripcion, unidadDeMedida, presentacion, precio, estado, fecha)
    except Exception as e:
        messagebox.showerror("Modificar", f"Error al modificar producto: {e}")
    else:
        messagebox.showinfo("Modificar", "Producto modificado exitosamente")
        frameProductoModificar.pack_forget()
        frameMenuCRUD.pack()
    
def cancelarModificar():
    frameProductoModificar.pack_forget()
    frameMenuCRUD.pack()
    
#eliminar
def onEliminar_click():
    frameMenuCRUD.pack_forget()
    frameProductoEliminar.pack()
    
def aceptarEliminar():
    try:
        codigo = int(entryCodigo.get())
        deleteProduct(codigo)
    except Exception as e:
        messagebox.showerror("Eliminar", f"Error al eliminar producto: {e}")
    else:
        messagebox.showinfo("Eliminar", "Producto eliminado exitosamente")
        frameProductoEliminar.pack_forget()
        frameMenuCRUD.pack()
    
def cancelarEliminar():
    frameProductoEliminar.pack_forget()
    frameMenuCRUD.pack()
    
def onRegresar_click():
    frameMenuCRUD.pack_forget()
    frameMenu.pack()

#inventario botones
def onBuscar_click():
    codigo = entryCodigoInv.get()
    fecha = entryFechaInv.get()
    descripcion = entryDescripcionInv.get()
    p = listProducts(codigo, fecha, descripcion)
    
    for i in tree.get_children():
        tree.delete(i)
        
    for producto in p:
        tree.insert("", "end", values=producto)

def onCancelar_click():
    frameInventario.pack_forget()
    frameMenu.pack()

#buttons functions

#login button
buttonLogin.config(command=on_login)

#menu buttons
buttonProductos.config(command=on_productos_click)
buttonInventario.config(command=on_inventario_click)

#crud buttons
#agregar
buttonAgregar.config(command=onAgregar_click)
buttonAceptarAgregar.config(command=aceptarAgregar)
buttonCancelarAgregar.config(command=cancelarAgregar)
buttonRegresar.config(command=onRegresar_click)
#modificar
buttonModificar.config(command=onModificar_click)
buttonAceptarModificar.config(command=aceptarModificar)
buttonCancelarModificar.config(command=cancelarModificar)

#eliminar
buttonEliminar.config(command=onEliminar_click)
buttonAceptarEliminar.config(command=aceptarEliminar)
buttonCancelarEliminar.config(command=cancelarEliminar)

#inventario botones
buttonBuscar.config(command=onBuscar_click)
buttonCancelar.config(command=onCancelar_click)

root.mainloop()