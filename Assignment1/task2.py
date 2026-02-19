def task2_assignment():
    # Using products from Task 1
    products = ["Milk", "Bread", "Toothpaste", "Shampoo", "Rice", "Soap", "Cooking Oil", "Biscuits"]

    # Parallel categories list (same length)
    categories = ["Dairy", "Bakery", "Personal Care", "Personal Care", "Grocery", "Personal Care", "Grocery", "Snacks"]
    #creating set from categories list
    categories_set = set(categories)
    #adding new category
    categories_set.add('Electronics')
    #print category to show only unique categories ie, ignoring duplicate
    for category in categories_set:
        print(category, end=" ")
    print()

    #check category exist with boolean result
    print("Personal Care" in categories_set)
    print("Luxury" in categories_set)

    #Optional: total unique categories using set
    total_unique = len(categories_set)
    print("total unique categories in set:",total_unique)


