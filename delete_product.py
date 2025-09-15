from product import Product
from inventory_utils import FILENAME, load_products, save_products

def delete_product():
    print("\nEliminar producto")

    try:
        name = input("Nombre del producto a eliminar: ").strip()
        if not name:
            raise ValueError("El nombre del producto es obligatorio")

        products = load_products()
        new_products = [p for p in products if p.name.lower() != name.lower()]

        if len(new_products) == len(products):
            print(f"Producto '{name}' no encontrado.")
            return

        save_products(new_products)
        print(f"Producto '{name}' eliminado exitosamente.")

    except Exception as e:
        print(f"Error al eliminar el producto: {str(e)}")

if __name__ == "__main__":
    delete_product()

