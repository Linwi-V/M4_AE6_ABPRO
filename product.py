class Product:
    def __init__(self, name: str, price: float, quantity: int, size: str):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.size = size

    def __str__(self):
        return f"{self.name} - {self.price} USD - {self.quantity} unidades - {self.size}"

    def display_details(self):
        print(f"Nombre: {self.name}")
        print(f"Precio: {self.price} USD")
        print(f"Cantidad: {self.quantity} unidades")
        print(f"Talla: {self.size}")
