class Inventario:
    """
    Clase que gestiona la lógica del inventario (backend).
    Usa una lista de diccionarios para los productos y una lista para las categorías.
    """
    def __init__(self):        
        self.productos = [
            {'id': 1, 'nombre': 'Laptop Gamer', 'categoria': 'Tecnología', 'cantidad': 10, 'precio': 1200.50},
            {'id': 2, 'nombre': 'Teclado Mecánico', 'categoria': 'Tecnología', 'cantidad': 30, 'precio': 85.00},
            {'id': 3, 'nombre': 'El Señor de los Anillos', 'categoria': 'Libros', 'cantidad': 50, 'precio': 26.00}
        ]
        self.categorias = ['Tecnología', 'Libros', 'Hogar']
        self._siguiente_id = 4
    def registrar_producto(self, nombre, categoria, cantidad, precio):
        """Añade un nuevo producto a la lista."""
        if not all([nombre, categoria, isinstance(cantidad, int), isinstance(precio, float)]):
            return False, "Datos inválidos. Verifique cantidad (entero) y precio (flotante)."        
        nuevo_producto = {
            'id': self._siguiente_id,
            'nombre': nombre,
            'categoria': categoria,
            'cantidad': cantidad,
            'precio': precio
        }
        self.productos.append(nuevo_producto)
        self._siguiente_id += 1
        return True, "Producto registrado con éxito."
    def editar_producto(self, id_producto, nuevo_nombre, nueva_categoria, nueva_cantidad, nuevo_precio):
        """Edita los datos de un producto existente por su ID."""
        for producto in self.productos:
            if producto['id'] == id_producto:
                producto['nombre'] = nuevo_nombre
                producto['categoria'] = nueva_categoria
                producto['cantidad'] = nueva_cantidad
                producto['precio'] = nuevo_precio
                return True, "Producto actualizado con éxito."
        return False, "Producto no encontrado."
    def crear_categoria(self, nombre_categoria):
        """Añade una nueva categoría a la lista si no existe."""
        if nombre_categoria and nombre_categoria not in self.categorias:
            self.categorias.append(nombre_categoria)
            return True, "Categoría creada con éxito."
        return False, "La categoría ya existe o el nombre es inválido."
    def generar_orden_compra(self, carrito):
        """
        Procesa una venta, actualiza el inventario y genera la factura.
        'carrito' es un diccionario: {id_producto: cantidad_a_comprar}
        """
        if not carrito:
            return None, "El carrito está vacío."
        detalles_factura = []
        total_venta = 0.0
        for producto in self.productos:
            if producto['id'] in carrito:
                cantidad_a_comprar = carrito[producto['id']]               
                if cantidad_a_comprar > producto['cantidad']:
                    return None, f"Stock insuficiente para '{producto['nombre']}'."                                
                producto['cantidad'] -= cantidad_a_comprar                                
                subtotal = producto['precio'] * cantidad_a_comprar
                total_venta += subtotal
                detalles_factura.append(
                    f"{producto['nombre']:<25} | {cantidad_a_comprar:<10} | ${producto['precio']:<10.2f} | ${subtotal:<10.2f}"
                )                
        factura_str = "=" * 65 + "\n"
        factura_str += " " * 25 + "FACTURA DE VENTA\n"
        factura_str += "=" * 65 + "\n"
        factura_str += f"{'Producto':<25} | {'Cantidad':<10} | {'P. Unit':<11} | {'Subtotal':<11}\n"
        factura_str += "-" * 65 + "\n"
        factura_str += "\n".join(detalles_factura)
        factura_str += "\n" + "-" * 65
        factura_str += f"\n{'TOTAL:':>53} ${total_venta:.2f}\n"
        factura_str += "=" * 65 + "\n"        
        return factura_str, "Venta realizada con éxito."