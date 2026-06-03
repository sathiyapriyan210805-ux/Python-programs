products = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
prices = [60000, 25000, 15000, 12000, 3000]

# 1. zip
combined = list(zip(products, prices))
print("Products and Prices:", combined)

# 2. filter
filtered = list(filter(lambda x: x[1] >= 15000, combined))
print("Products with price >= 15000:", filtered)

# 3. map (10% discount)
discounted = list(map(
    lambda x: (x[0], int(x[1] * 0.9)),
    filtered
))
print("Discounted:", discounted)

# 4. list comprehension (final price >= 20000)
premium_products = [x[0] for x in discounted if x[1] >= 20000]
print("Premium Products:", premium_products)

# 5. sorted (ascending by price)
sorted_products = sorted(combined, key=lambda y: y[1])
print("Sorted by price:", sorted_products)
