# Data Structures Assignment

## Overview

This assignment demonstrates fundamental Python data structures including **lists**, **tuples**, **sets**, and **dictionaries**. Each task builds upon foundational concepts to show practical applications of these data structures in managing product inventory and pricing data.

---

## Assignment Objectives

- Master the usage of Python's built-in data structures
- Understand the differences between mutable and immutable data structures
- Work with collections to organize and manipulate data
- Practice iteration and data retrieval techniques

---

## Project Structure

```
Assignment1/
├── task1.py                          # Lists and Tuples
├── task2.py                          # Sets Operations
├── task3.py                          # Dictionaries
├── task4.py                          # Combined Data Structures
├── data_structures_assignment.py     # Main execution file
└── README.md                         # Documentation
```

---

## Task Descriptions

### Task 1: Lists and Tuples

**File:** `task1.py`  
**Concepts:** Creating, accessing, modifying, and converting between data structures

**Key Operations:**
- Create a list of product names
- Create a tuple containing product details (name, price, category)
- Access specific elements using indexing
- Append new products to the list
- Convert tuples to lists and vice versa
- Modify tuple data by converting and updating

**Example Output:**
```
Bread   Biscuits
Milk Bread Toothpaste Shampoo Rice Soap Cooking Oil Biscuits chair book
('Buiscuits', 2900, 'Snacks')
```

---

### Task 2: Sets Operations

**File:** `task2.py`  
**Concepts:** Set creation, membership testing, and finding unique elements

**Key Operations:**
- Create a set from a categories list to automatically remove duplicates
- Add new categories to the set
- Check if a category exists using the `in` operator
- Find the total number of unique categories

**Data Structure:**
- Products: 8 items across multiple categories
- Categories: Dairy, Bakery, Personal Care, Grocery, Snacks

**Example Output:**
```
Dairy Bakery Personal Care Grocery Snacks Electronics
True
False
total unique categories in set: 6
```

---

### Task 3: Dictionaries

**File:** `task3.py`  
**Concepts:** Dictionary creation, modification, and data analysis

**Key Operations:**
- Create a price dictionary with product names as keys and prices as values
- Add new product-price pairs using `update()` method
- Update existing product prices
- Remove products using `pop()` method with error handling
- Calculate the average price of all products
- Find the product with maximum price
- Find the product with minimum price

**Example Output:**
```
product avg: 108.33
max price product: Shampoo 220
max price product: Soap 35
```

---

### Task 4: Combined Data Structures

**File:** `task4.py`  
**Concepts:** Integrating multiple data structures for complex data organization

**Key Operations:**
- Combine product, price, and category data into a catalog using tuples
- Group products by category using a dictionary
- Find the category with the most products

**Data Structure Hierarchy:**
```
Catalog (List of Tuples):
[(product_name, price, category), ...]

Category to Products (Dictionary):
{category: [product1, product2, ...], ...}
```

**Example Output:**
```
Catalog: [('Milk', 65, 'Dairy'), ('Bread', 40, 'Bakery'), ...]

category_to_products: {
    'Dairy': ['Milk'],
    'Bakery': ['Bread'],
    'Personal Care': ['Toothpaste', 'Shampoo', 'Soap'],
    'Grocery': ['Rice', 'Cooking Oil'],
    'Snacks': ['Biscuits']
}

maximum number of products: ['Toothpaste', 'Shampoo', 'Soap']
```

---

## How to Run

### Run All Tasks
Execute the main assignment file to run all tasks:
```bash
python data_structures_assignment.py
```

### Run Individual Tasks
To run a specific task:
```bash
python task1.py
python task2.py
python task3.py
python task4.py
```

---

## Key Concepts Covered

| Data Structure | Mutable | Use Case |
|---|---|---|
| **List** | Yes | Ordered collection of items that can be modified |
| **Tuple** | No | Fixed collection of items; good for structured data |
| **Set** | Yes | Collection of unique items; efficient for membership testing |
| **Dictionary** | Yes | Key-value pairs; optimal for lookup operations |

---

## Learning Outcomes

Upon completion of this assignment, you should be able to:

✓ Create and manipulate lists, tuples, sets, and dictionaries  
✓ Choose the appropriate data structure for a given problem  
✓ Perform common operations like adding, removing, and searching for elements  
✓ Understand when to use mutable vs. immutable data structures  
✓ Implement nested and combined data structures for complex data organization  
✓ Write efficient code for data retrieval and analysis

---

## Notes

- **Task 1** focuses on basic list operations and tuple-to-list conversions
- **Task 2** demonstrates the power of sets for eliminating duplicates
- **Task 3** shows how dictionaries are ideal for lookups and data analysis operations
- **Task 4** integrates everything into a practical inventory management scenario
