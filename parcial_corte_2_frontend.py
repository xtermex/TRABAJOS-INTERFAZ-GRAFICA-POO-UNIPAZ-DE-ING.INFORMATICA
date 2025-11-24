import tkinter as tk
from tkinter import ttk, messagebox
from backend import Inventario 
class App(tk.Tk):
    """
    Clase que gestiona la interfaz gráfica (frontend).
    """
    def __init__(self, inventario_backend):
        super().__init__()
        self.inventario = inventario_backend
        
        self.title("Sistema de Gestión de Inventario")
        self.geometry("800x500")
        
        frame_botones = tk.Frame(self)
        frame_botones.pack(pady=10)
        
        tk.Button(frame_botones, text="Registrar Producto", command=self.abrir_ventana_producto).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Editar Producto", command=self.abrir_ventana_producto_editar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Crear Categoría", command=self.abrir_ventana_categoria).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Generar Orden de Compra", command=self.abrir_ventana_orden).pack(side=tk.LEFT, padx=5)
        
        self.tree = ttk.Treeview(self, columns=("ID", "Nombre", "Categoría", "Cantidad", "Precio"), show="headings")
        self.tree.heading("ID", text="ID")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Categoría", text="Categoría")
        self.tree.heading("Cantidad", text="Cantidad")
        self.tree.heading("Precio", text="Precio ($)")
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)
        
        self.actualizar_lista_productos()

    def actualizar_lista_productos(self):
        """Limpia y recarga la tabla con los datos del backend."""
        for item in self.tree.get_children():
            self.tree.delete(item)
        for producto in self.inventario.productos:
            self.tree.insert("", "end", values=(producto['id'], producto['nombre'], producto['categoria'], producto['cantidad'], f"{producto['precio']:.2f}"))

    def abrir_ventana_producto(self):
        """Abre una ventana para registrar un nuevo producto."""
        top = tk.Toplevel(self)
        top.title("Registrar Nuevo Producto")
        top.geometry("300x250")

        tk.Label(top, text="Nombre:").pack(pady=5)
        nombre_entry = tk.Entry(top)
        nombre_entry.pack()

        tk.Label(top, text="Categoría:").pack(pady=5)
        categoria_combobox = ttk.Combobox(top, values=self.inventario.categorias)
        categoria_combobox.pack()

        tk.Label(top, text="Cantidad:").pack(pady=5)
        cantidad_entry = tk.Entry(top)
        cantidad_entry.pack()

        tk.Label(top, text="Precio:").pack(pady=5)
        precio_entry = tk.Entry(top)
        precio_entry.pack()
        
        def registrar():
            try:
                exito, mensaje = self.inventario.registrar_producto(
                    nombre_entry.get(),
                    categoria_combobox.get(),
                    int(cantidad_entry.get()),
                    float(precio_entry.get())
                )
                messagebox.showinfo("Resultado", mensaje)
                if exito:
                    self.actualizar_lista_productos()
                    top.destroy()
            except ValueError:
                messagebox.showerror("Error", "Cantidad y Precio deben ser números.")

        tk.Button(top, text="Guardar", command=registrar).pack(pady=20)

    def abrir_ventana_producto_editar(self):
        """Abre una ventana para editar el producto seleccionado."""
        seleccion = self.tree.focus()
        if not seleccion:
            messagebox.showwarning("Selección", "Por favor, seleccione un producto para editar.")
            return

        datos_producto = self.tree.item(seleccion, 'values')
        id_prod, nombre, categoria, cantidad, precio = datos_producto
        
        top = tk.Toplevel(self)
        top.title(f"Editando: {nombre}")
        top.geometry("300x250")

        tk.Label(top, text="Nombre:").pack(pady=5)
        nombre_entry = tk.Entry(top)
        nombre_entry.insert(0, nombre)
        nombre_entry.pack()

        tk.Label(top, text="Categoría:").pack(pady=5)
        categoria_combobox = ttk.Combobox(top, values=self.inventario.categorias)
        categoria_combobox.set(categoria)
        categoria_combobox.pack()

        tk.Label(top, text="Cantidad:").pack(pady=5)
        cantidad_entry = tk.Entry(top)
        cantidad_entry.insert(0, cantidad)
        cantidad_entry.pack()

        tk.Label(top, text="Precio:").pack(pady=5)
        precio_entry = tk.Entry(top)
        precio_entry.insert(0, precio.replace('$', ''))
        precio_entry.pack()

        def guardar_cambios():
            try:
                exito, mensaje = self.inventario.editar_producto(
                    int(id_prod),
                    nombre_entry.get(),
                    categoria_combobox.get(),
                    int(cantidad_entry.get()),
                    float(precio_entry.get())
                )
                messagebox.showinfo("Resultado", mensaje)
                if exito:
                    self.actualizar_lista_productos()
                    top.destroy()
            except ValueError:
                messagebox.showerror("Error", "Cantidad y Precio deben ser números válidos.")
        
        tk.Button(top, text="Guardar Cambios", command=guardar_cambios).pack(pady=20)

    def abrir_ventana_categoria(self):
        """Abre una ventana para crear una nueva categoría."""
        top = tk.Toplevel(self)
        top.title("Crear Nueva Categoría")
        top.geometry("300x150")

        tk.Label(top, text="Nombre de la nueva categoría:").pack(pady=10)
        categoria_entry = tk.Entry(top)
        categoria_entry.pack()

        def crear():
            exito, mensaje = self.inventario.crear_categoria(categoria_entry.get())
            messagebox.showinfo("Resultado", mensaje)
            if exito:
                top.destroy()
        
        tk.Button(top, text="Crear", command=crear).pack(pady=20)
    
    def abrir_ventana_orden(self):
        """Abre la ventana para gestionar la orden de compra."""
        top = tk.Toplevel(self)
        top.title("Generar Orden de Compra")
        top.geometry("500x400")
        
        carrito = {}
        
        tk.Label(top, text="Seleccionar Producto:").pack(pady=5)
        nombres_productos = [p['nombre'] for p in self.inventario.productos]
        producto_combobox = ttk.Combobox(top, values=nombres_productos, state="readonly")
        producto_combobox.pack()

        tk.Label(top, text="Cantidad:").pack(pady=5)
        cantidad_spinbox = tk.Spinbox(top, from_=1, to=999)
        cantidad_spinbox.pack()
        
        tk.Label(top, text="Carrito de Compras:").pack(pady=10)
        carrito_listbox = tk.Listbox(top)
        carrito_listbox.pack(fill="x", padx=10)

        def agregar_al_carrito():
            nombre_sel = producto_combobox.get()
            cantidad_sel = int(cantidad_spinbox.get())
            
            if not nombre_sel: return    
            
            producto_obj = next((p for p in self.inventario.productos if p['nombre'] == nombre_sel), None)
            
            if producto_obj:
                id_prod = producto_obj['id']
                carrito[id_prod] = carrito.get(id_prod, 0) + cantidad_sel
                
                
                carrito_listbox.delete(0, tk.END)
                for id_p, cant in carrito.items():
                    nombre_p = next(p['nombre'] for p in self.inventario.productos if p['id'] == id_p)
                    carrito_listbox.insert(tk.END, f"{nombre_p} - Cantidad: {cant}")
        
        tk.Button(top, text="Agregar al Carrito", command=agregar_al_carrito).pack(pady=10)

        def finalizar_compra():
            factura, mensaje = self.inventario.generar_orden_compra(carrito)
            if factura:
                self.mostrar_factura(factura)
                messagebox.showinfo("Éxito", f"{mensaje}\nLa factura se ha generado.")
                self.actualizar_lista_productos()
                top.destroy()
            else:
                messagebox.showerror("Error en la Venta", mensaje)
        
        tk.Button(top, text="Finalizar Compra", command=finalizar_compra).pack(pady=10)

    def mostrar_factura(self, factura_texto):
        """Muestra la factura en una nueva ventana."""
        ventana_factura = tk.Toplevel(self)
        ventana_factura.title("Factura de Compra")
        ventana_factura.geometry("400x500")

        text_widget = tk.Text(ventana_factura, wrap="word")
        text_widget.pack(fill="both", expand=True, padx=10, pady=10)
               
        text_widget.insert(tk.END, factura_texto)
        text_widget.config(state="disabled")

if __name__ == "__main__":
    inventario_backend = Inventario()
    app = App(inventario_backend)
    app.mainloop()