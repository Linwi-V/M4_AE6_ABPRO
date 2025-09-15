from product import Product
from inventory_utils import load_products

def backup_inventory():
    print("\nRealizando copia de seguridad del inventario")

    try:
        products = load_products()

        backup_filename = "backup_inventory.txt"
        with open(backup_filename, "w", encoding="utf-8") as backup_file:
            for product in products:
                backup_file.write(f"{product.name}, {product.price} USD, {product.quantity} unidades, {product.size}\n")

        print(f"Copia de seguridad realizada exitosamente en {backup_filename}")

    except Exception as e:
        print(f"Error al realizar la copia de seguridad: {e}")

    finally:
        print("Proceso de copia de seguridad finalizado.")

if __name__ == "__main__":
    backup_inventory()
