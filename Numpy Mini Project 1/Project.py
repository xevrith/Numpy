import numpy as np

products = ["Notebook", "Pen", "Water Bottle", "Backpack", "Headphones", "USB Cable"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

prices = np.array([50, 10, 150, 800, 1200, 250])

sales = np.array([
    [20, 25, 18, 30, 22, 35, 28],  # Notebook
    [40, 35, 50, 45, 60, 55, 48],  # Pen
    [8, 12, 10, 15, 9, 18, 14],    # Water Bottle
    [3, 5, 4, 6, 2, 8, 7],         # Backpack
    [5, 7, 6, 9, 8, 12, 10],       # Headphones
    [15, 18, 20, 16, 22, 25, 19]   # USB Cable
])

print("="*10,"="*10)

print(f"Sales Shape : {sales.shape}")
print(f"Sales Size : {sales.size}")
print(f"Sales Dimention : {sales.ndim}")
print(f"Sales Data Type : {sales.dtype}")

print("="*10,"="*10)
print()
print("="*10,"="*10)

print(f"Backpack Price : {prices[3]}")
print(f"Notebook sales for Wednesday : \n{sales[:,2]}")
print(f"Sales for all products on Saturday : \n{sales[:,-1]}")
print(f"Sales for the first 3 products : \n{sales[0:3,0:8]}")
print(f"Sales for the last 3 days : \n{sales[:,4:8]}")

print("="*10,"="*10)
print()
print("="*10,"="*10)

print(f"Total units sold for each product across the week : {np.sum(sales,axis=1)}")
print(f"Total units sold each day across all products. : {np.sum(sales,axis=0)}")
print(f"Average daily sales for each product. : {np.round(np.mean(sales,axis=1),2)}")
print(f"Highest Value : {np.max(sales)}")
print(f"Lowest Value : {np.min(sales)}")
sub_total = np.sum(sales,axis=1)
print(f"Total revenue for each product:{sub_total * prices}")
weekly_sales = np.sum(sales,axis=1) * prices
print(f"the store’s total revenue for the week.{np.sum(weekly_sales)}")

print("="*10,"="*10)
print()
print("="*10,"="*10)

print(f"All sales values greater than 20. : {sales[sales > 20]}")
total_units = np.sum(sales,axis=0)
print(f"Products sold more than 100 units during the week. : {total_units[total_units > 100]}")
notebook_sales = sales[0]
print(f"Days when Notebook sales were at least 25 units. : {notebook_sales[notebook_sales < 25]}")
print(f"products with a unit price above ₹500. : {prices[prices > 500]}")

print("="*10,"="*10)
print()
print("="*10,"="*10)

sales_array = sales * 1.05
sales + sales_array
sales[3][4] = 4
print(f"Increase every sales value by 5%. \n{sales_array}")
print(f"Apply a 10% discount to all prices. \n{prices * (1 - 10 / 100)}")
print(f"Apply a 10% discount to all prices. \n{sales}")
new_arr = sales[:,4:6]
print(f"Friday & Saturday sales : \n{new_arr}")