from product import Product
from inventory_utils import FILENAME

def add_new_product():
    print("\nAñadir nuevo producto")

    try:
        name = input("Nombre del producto: ").strip()
        price_input = input("Precio (solo número, ej: 15): ").strip()
        quantity_input = input("Cantidad (solo número, ej: 50): ").strip()
        size = input("Talla (ej: M, L, 42, Talla Única): ").strip()

        if not all([name, price_input, quantity_input, size]):
            raise ValueError("Todos los campos son obligatorios")

        price = float(price_input)
        quantity = int(quantity_input)

        new_product = Product(name, price, quantity, size)

        with open(FILENAME, "a", encoding="utf-8") as file:
            file.write(f"{new_product.name}, {new_product.price} USD, {new_product.quantity} unidades, {new_product.size}\n")

        print("\nProducto agregado exitosamente!")

    except ValueError as e:
        print(f"\nError: {str(e)}")
    except Exception as e:
        print(f"\nError inesperado al agregar el producto: {str(e)}")

if __name__ == "__main__":
    add_new_product()
