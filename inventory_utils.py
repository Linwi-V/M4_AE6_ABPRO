from product import Product

FILENAME = "inventario.txt"

def load_products() -> list[Product]:
    products = []
    try:
        with open(FILENAME, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip():
                    parts = line.strip().split(",")
                    if len(parts) == 4:
                        try:
                            name = parts[0].strip()
                            price = float(parts[1].replace("USD", "").strip())
                            quantity = int(parts[2].replace("unidades", "").strip())
                            size = parts[3].strip()
                            products.append(Product(name, price, quantity, size))
                        except ValueError:
                            print(f"Error al interpretar el producto: {line.strip()}")
    except FileNotFoundError:
        pass
    return products

def save_products(products: list[Product]):
    with open(FILENAME, "w", encoding="utf-8") as file:
        for product in products:
            file.write(f"{product.name}, {product.price} USD, {product.quantity} unidades, {product.size}\n")
