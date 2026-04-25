import requests

BASE_URL = "http://127.0.0.1:5000"

def menu():
    print("\n--- Inventory Menu ---")
    print("1. View all products")
    print("2. View product by ID")
    print("3. Add product")
    print("4. Update product")
    print("5. Delete product")
    print("6. Exit")

def main():
    while True:
        menu()
        choice = input("Choose option: ")

        if choice == "1":
            res = requests.get(f"{BASE_URL}/inventory")
            print(res.json())

        elif choice == "2":
            item_id = input("Enter ID: ")
            res = requests.get(f"{BASE_URL}/inventory/{item_id}")
            print(res.json())

        elif choice == "3":
            barcode = input("Enter barcode: ")
            price = input("Enter price: ")
            stock = input("Enter stock: ")

            data = {
                "barcode": barcode,
                "price": int(price),
                "stock": int(stock)
            }

            res = requests.post(f"{BASE_URL}/inventory", json=data)
            print(res.json())

        elif choice == "4":
            item_id = input("Enter ID: ")
            price = input("New price: ")
            stock = input("New stock: ")

            data = {
                "price": int(price),
                "stock": int(stock)
            }

            res = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=data)
            print(res.json())

        elif choice == "5":
            item_id = input("Enter ID: ")
            res = requests.delete(f"{BASE_URL}/inventory/{item_id}")
            print(res.json())

        elif choice == "6":
            print("Exiting...")
            break

        else:
            print("Invalid choice")
            
if __name__ == "__main__":
    main()