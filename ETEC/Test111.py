
inventory = []

print(=========== ADD =============)
def add_item(item_id, name, price, quantity):
    item = {
        "item_id": item_id,
        "name": name,
        "price": price,
        "quantity": quantity
    }
    inventory.append(item)
    print(f"Item '{name}' added successfully.")

print(=========== UPDATE =============)
def update_quantity(item_id, new_quantity):
    for item in inventory:
        if item["item_id"] == item_id:
            item["quantity"] = new_quantity
            print(f"Quantity updated for item ID {item_id}.")
            return
    print("Item not found.")

print(=========== REMOVE =============)
def remove_item(item_id):
    for item in inventory:
        if item["item_id"] == item_id:
            inventory.remove(item)
            print(f"Item ID {item_id} removed successfully.")
            return
    print("Item not found.")

print(=========== DISPLAY =============)
def display_inventory():
    if not inventory:
        print("Inventory is empty.")
        return

    print("\nInventory List:")
    print("-" * 40)
    for item in inventory:
        print(f"ID: {item['item_id']}")
        print(f"Name: {item['name']}")
        print(f"Price: ${item['price']}")
        print(f"Quantity: {item['quantity']}")
        print("-" * 40)
        
print(=========== SEARCH =============)
def search_item_by_name(name):
    found = False

    for item in inventory:
        if item["name"].lower() == name.lower():
            print("\nItem Found:")
            print(f"ID: {item['item_id']}")
            print(f"Name: {item['name']}")
            print(f"Price: ${item['price']}")
            print(f"Quantity: {item['quantity']}")
            found = True

    if not found:
        print("Item not found.")


add_item(1, "Laptop", 1200, 5)
add_item(2, "Mouse", 25, 20)
add_item(3, "Keyboard", 45, 10)

display_inventory()

update_quantity(2, 15)

search_item_by_name("Mouse")

remove_item(3)

display_inventory()