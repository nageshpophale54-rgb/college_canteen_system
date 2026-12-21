
# College Canteen Order Queue System

# Creating an empty queue
orders = []

while True:
    print("\n===== COLLEGE CANTEEN =====")
    print("1. Place Order")
    print("2. Serve Order")
    print("3. Display Orders")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    # Place a new order
    if choice == 1:
        name = input("Enter student name: ")
        food = input("Enter food item: ")

        order = name + " - " + food

        orders.append(order)

        print("Order placed successfully!")

    # Serve the first order
    elif choice == 2:
        if len(orders) == 0:
            print("No orders available!")
        else:
            served = orders.pop(0)
            print("Order served:", served)

    # Display all pending orders
    elif choice == 3:
        if len(orders) == 0:
            print("No pending orders!")
        else:
            print("\nPending Orders:")
            for order in orders:
                print(order)

    # Exit the program
    elif choice == 4:
        print("Thank you for visiting the canteen!")
        break

    else:
        print("Invalid choice! Please try again.")
