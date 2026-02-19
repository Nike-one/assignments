def task3_assignment():
    # 1. Create price dictionary
    price_dict = {
    "Milk": 60,
    "Bread": 40,
    "Toothpaste": 120,
    "Shampoo": 220,
    "Rice": 80,
    "Soap": 35
    }
    
    #adding new product with price in dictionary
    price_dict.update({'Pen':100})
    #updating price of existing dictionary
    price_dict['Bread'] = 80
    #Removing product by name from from dictionary
    product = 'boat'
    try:
        price_dict.pop(product)
        print("product removed from dictionary")
    except KeyError:
        print("product don't exist in dictionary")

    total_sum = 0
    #average of all prices in dictionary
    for item in price_dict:
        total_sum = total_sum + price_dict[item]
    
    price_average = total_sum/len(price_dict)
    print('product avg:', price_average)

    #Optional: max and min price product
    max_price = 0
    max_price_product = ""
    for item in price_dict:
        if max_price < price_dict[item]:
            max_price = price_dict[item]
            max_price_product = item
        
    print("max price product:", max_price_product,max_price)

    min_price = float('inf')
    min_price_product = ""
    for item in price_dict:
        if min_price > price_dict[item]:
            min_price = price_dict[item]
            min_price_product = item
    print("max price product:", min_price_product,min_price)

    