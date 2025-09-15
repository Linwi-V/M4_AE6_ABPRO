from product import Product
from inventory_utils import FILENAME, load_products, save_products

def modify_product():
    print("\nModificar producto")

    try:
        name = input("Nombre del producto a modificar: ").strip()
        if not name:
            raise ValueError("El nombre del producto es obligatorio")

        products = load_products()
        found = False

        for product in products:
            if product.name.lower() == name.lower():
                print(f"Producto encontrado:")
                product.display_details()
                
                new_price = input("Nuevo precio (dejar en blanco para no cambiar): ").strip()
                new_quantity = input("Nueva cantidad (dejar en blanco para no cambiar): ").strip()
                new_size = input("Nuevo tamaño (dejar en blanco para no cambiar): ").strip()

                if new_price:
                    product.price = float(new_price)
                if new_quantity:
                    product.quantity = int(new_quantity)
                if new_size:
                    product.size = new_size

                print("Producto modificado:")
                product.display_details()
                found = True
                break

        if not found:
            print(f"Producto '{name}' no encontrado.")
            return

        save_products(products)
        print("Producto modificado exitosamente.")

    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")

if __name__ == "__main__":
    modify_product()
