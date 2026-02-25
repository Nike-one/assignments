# ==============================
# Task 1: Discount Rules
# ==============================

print("\n--- Task 1: Discount Rules ---")

order_input = input("Enter order amount: ")

if order_input.isdigit():
    order_amount = int(order_input)

    if order_amount >= 2000:
        discount = 15
    elif order_amount >= 1500:
        discount = 10
    elif order_amount >= 1000:
        discount = 7
    else:
        discount = 0

    discount_amount = (discount / 100) * order_amount
    subtotal = order_amount - discount_amount

    tax = 0.05 * subtotal
    final_total = subtotal + tax

    print("Order Amount:", order_amount)
    print("Discount:", discount, "%")
    print("Subtotal:", subtotal)
    print("Tax:", tax)
    print("Final Total:", final_total)

else:
    print("Error: Invalid input for order amount.")


# ==============================
# Task 2: Process Multiple Orders
# ==============================

print("\n--- Task 2: Process Multiple Orders ---")

orders = [1200, 2500, 800, 1750, 3000]

total_revenue = 0
discounted_orders = 0

print("Order -> Discount% -> Final Amount")

for order_amount in orders:

    if order_amount >= 2000:
        discount = 15
    elif order_amount >= 1500:
        discount = 10
    elif order_amount >= 1000:
        discount = 7
    else:
        discount = 0

    if discount > 0:
        discounted_orders = discounted_orders + 1

    discount_amount = (discount / 100) * order_amount
    final_amount = order_amount - discount_amount

    total_revenue = total_revenue + final_amount

    print(order_amount, "->", discount, "% ->", final_amount)

print("Total Revenue:", total_revenue)
print("Discounted Orders:", discounted_orders)


# ==============================
# Task 3: User Menu
# ==============================

print("\n--- Task 3: User Menu ---")

orders = []

while True:
    print("\nMenu:")
    print("1 - Add order amount")
    print("2 - Show all orders")
    print("q - Quit")

    choice = input("Enter choice: ")

    if choice == 'q':
        print("Exiting menu...")
        break

    if choice == '1':
        order_input = input("Enter order amount: ")

        if order_input.isdigit():
            orders.append(int(order_input))
            print("Order added.")
        else:
            print("Invalid input.")
            continue

    elif choice == '2':
        if len(orders) == 0:
            print("No orders available.")
            continue

        total_revenue = 0

        print("Order -> Discount% -> Final Amount")

        for order_amount in orders:

            if order_amount >= 2000:
                discount = 15
            elif order_amount >= 1500:
                discount = 10
            elif order_amount >= 1000:
                discount = 7
            else:
                discount = 0

            discount_amount = (discount / 100) * order_amount
            final_amount = order_amount - discount_amount

            total_revenue = total_revenue + final_amount

            print(order_amount, "->", discount, "% ->", final_amount)

        print("Total Revenue:", total_revenue)

    else:
        print("Invalid choice.")
        continue


# ==============================
# Task 5: Loop Control
# ==============================

print("\n--- Task 5: Loop Control ---")

daily = [200, 150, 0, 400, 50, -1, 300]

total_sales = 0

for sale in daily:

    if sale == -1:
        print("Corrupted data found. Stopping...")
        break

    if sale == 0:
        print("No sales. Skipping...")
        continue

    total_sales = total_sales + sale
    print("Added:", sale, "| Running Total:", total_sales)

print("Final Total Sales:", total_sales)