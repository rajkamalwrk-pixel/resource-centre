# ============================================================
# Resource Centre System
# ============================================================



# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


cameras = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]

laptops = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count


def menu():
    choice = -1

    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")

        choice = int(input("Enter your choice >"))

        if not MENU_MIN <= choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")

    return choice


def add_item():
    print_header("Add an item")

    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type >"))

    if item_type == TYPE_CAMERA:
        asset_tag = input("Enter asset tag >")
        description = input("Enter description >")
        cameras.append([asset_tag, description, AVAILABLE, ""])
        print("Digital camera added.")

    elif item_type == TYPE_LAPTOP:
        asset_tag = input("Enter asset tag >")
        description = input("Enter description >")
        laptops.append([asset_tag, description, AVAILABLE, ""])

        print("Laptop added.")

    else:
        print("Invalid item type.")


def display_items():
    print_header("Display available items")

    for item in cameras:
        if item[2] == AVAILABLE:
            print(item[0], item[1])

    for item in laptops:
        if item[2] == AVAILABLE:
            print(item[0], item[1])


def loan_item():
    print_header("Loan an item")

    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type >"))

    if item_type == TYPE_CAMERA:
        for item in cameras:
            if item[2] == AVAILABLE:
                print(item[0], item[1])

        asset_tag = input("Enter asset tag >")
        due_date = input("Enter due date >")

        for item in cameras:
            if item[0] == asset_tag:
                if item[2] == AVAILABLE:
                    item[2] = LOANED
                    item[3] = due_date
                    print("Camera", asset_tag, "loaned out.")

    elif item_type == TYPE_LAPTOP:
        for item in laptops:
            if item[2] == AVAILABLE:
                print(item[0], item[1])

        asset_tag = input("Enter asset tag >")
        due_date = input("Enter due date >")

        for item in laptops:
            if item[0] == asset_tag:
                if item[2] == AVAILABLE:
                    item[2] = LOANED
                    item[3] = due_date
                    print("Laptop", asset_tag, "loaned out.")

    else:
        print("Invalid item type.")


def return_item():
    print_header("Return an item")

    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")

    item_type = int(input("Enter option to select item type >"))

    if item_type == TYPE_CAMERA:
        asset_tag = input("Enter asset tag >")

        for item in cameras:
            if item[0] == asset_tag:
                item[2] = AVAILABLE
                item[3] = ""
                print("Camera", asset_tag, "returned.")

    elif item_type == TYPE_LAPTOP:
        asset_tag = input("Enter asset tag >")

        for item in laptops:
            if item[0] == asset_tag:
                item[2] = AVAILABLE
                item[3] = ""
                print("Laptop", asset_tag, "returned.")

    else:
        print("Invalid item type.")


def display_counts():
    print_header("Available item counts")

    camera_count = count_available(cameras)
    laptop_count = count_available(laptops)

    print("Available cameras:", camera_count)
    print("Available laptops:", laptop_count)
    print("Total available items:", camera_count + laptop_count)


def go():
    choice = menu()

    while choice != 0:
        if choice == 1:
            add_item()

        elif choice == 2:
            display_items()

        elif choice == 3:
            loan_item()

        elif choice == 4:
            return_item()

        elif choice == 5:
            display_counts()

        else:
            print("Invalid choice.")

        choice = menu()

    print("Good bye.")


go()
