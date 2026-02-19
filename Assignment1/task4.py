products = ["Milk", "Bread", "Toothpaste", "Shampoo", "Rice", "Soap", "Cooking Oil", "Biscuits"]

price_dict = {
    "Milk": 65,
    "Bread": 40,
    "Toothpaste": 120,
    "Shampoo": 220,
    "Rice": 80,
    "Soap": 35,
    "Cooking Oil": 180,
    "Biscuits": 25
}

categories = ["Dairy", "Bakery", "Personal Care", "Personal Care", "Grocery", "Personal Care", "Grocery", "Snacks"]

catalog = []
for i in range(len(products)):
    catalog.append((products[i], price_dict[products[i]], categories[i]))

print("Catalog:", catalog)


category_to_products = {}
for product, price, category in catalog:
    if category not in category_to_products:
        category_to_products[category] = []
    category_to_products[category].append(product)

			
print(category_to_products)
max_product_list = 0
max_category = ""
for product in category_to_products:
	if len(category_to_products[product]) > max_product_list:
		max_product_list =  len(category_to_products[product])
		max_category = product
		
print("maximum number of products: ", category_to_products[max_category])