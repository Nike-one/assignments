def task1_assignment():
    #list of named products
    products = ["Milk", "Bread", "Toothpaste", "Shampoo", "Rice", "Soap", "Cooking Oil", "Biscuits"]


    #tuple that stores product name, price and category
    sample_product = ('Buiscuits', 2700, "Snacks")

    #printing 2nd and last product from product list
    print(products[1]," ", products[len(products)-1])

    #appending 2 products in product's list
    products.append('chair')
    products.append('book')

    #printing complete list of products
    for product in products:
        print(product, end=" ")
    print()

    #Optional: convert tuple to list
    sample_product_list = list(sample_product)
    #edit list
    sample_product_list[1] = 2900
    #convert back to tuple
    convert_tuple = tuple(sample_product_list)
    print(convert_tuple)






