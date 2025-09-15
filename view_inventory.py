from inventory_utils import load_products

def view_all_products():
    print("\nInventario completo de Moda Xpress")
    try:
        products = load_products()
        if not products:
            print("No hay productos en el inventario")
            return

        for i, product in enumerate(products, 1):
            print(f"\nProducto {i}:")
            product.display_details()
            print("-" * 30)

        print(f"\nTotal de productos: {len(products)}")

    except (IOError, OSError) as e:
        print(f"Error de E/S al acceder al archivo de inventario: {str(e)}")
    except ValueError as e:
        print(f"Error en el formato de los datos del inventario: {str(e)}")

if __name__ == "__main__":
    view_all_products()
