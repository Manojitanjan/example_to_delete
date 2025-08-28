''' 
•You need to check which items are low in stock (less than 5 left).
•You need to update inventory when customers make purchases.
•You need to generate a full report of all stock available by iterating through all the data in a dictionary
•You need to add new products to the store easily.

Skills:
- Loop through dictionary to check stock levels
- Update values dynamically when products purchased
- Check for missing items to avoid errors in look up
'''

# Cost Menu example
product_cost = {
    'keychain': 5.99,
    'postcard': 2.50,
    'travel wallet': 25.99,
    'carryon luggage': 49.99,
    'luggage tags': 5.99
}
product_inventory = {
    'keychain': 20,
    'postcard': 200,
    'travel wallet': 5,
    'carryon luggage': 3,
    'luggage tags': 12,
    'flexi dragon': 2
}


# Travel Agency Vacation Packages
vacation_packages = {
    "Paris": {"duration": 7, "cost": 2499, "season": "Spring", "packages-available": 2},
    "Bali": {"duration": 10, "cost": 3299, "season": "Summer", "packages-available": 0},
    "New York": {"duration": 4, "cost": 1899, "season": "Winter", "packages-available": 42},
    "Caribbean": {"duration": 7, "cost": 2799, "season": "Fall",  "packages-available": 6}
}

# 1. Direct lookup - will raise KeyError if key doesn't exist
# print('cost of a keychain', product_cost['keychain'])
# print('cost of flexi dragon', product_cost['flexi dragon']) # if I try this I will get a KeyError, because it isn't in the dictionary

# print(vacation_packages['Bali']['cost'])

# 2. Membership testing with 'in' operator

# if 'people' in vacation_packages['Bali']:
#     print('yes')
# else:
#     print('no')

# if 'flexi dragon' in product_cost:
#     print(product_cost['flexi dragon'])
# else: 
#     print('''we don't have a cost on the flexi dragon''')

# if 'keychain' in product_cost:
#     print(product_cost['keychain'])
# else: 
#     print('''we don't have a cost on the keychain''')

# 3. Using get() 
# print('price of keychain', product_cost.get('keychain'))
# print('price of the flexi dragon', product_cost.get('flexi dragon'))

# print(vacation_packages.get('Paris'))
# print(vacation_packages.get('Tokyo', 'there is no package with that destination'))

# how much would 5 items cost?
quantity = 5
item = 'keychain'
# print(f'{quantity} {item} would cost {quantity * product_cost.get(item):.02f}')
item = 'flexi dragon'
# print(f'{quantity} {item} would cost {quantity * product_cost.get(item):.02f}') # doesn't work?

# 4. Using get() with default value - returns None if key doesn't exist
quantity = 5
# item = 'keychain'
# print(f'{quantity} {item} would cost {quantity * product_cost.get(item, 0):.02f}')
# item = 'flexi dragon'
# print(f'{quantity} {item} would cost {quantity * product_cost.get(item, 0):.02f}')


# 5. make a purchase, changing the values in a dictionary

# product_cost['keychain'] = product_cost.get('keychain',0) * .9
# print(product_cost['keychain'])
# product_cost['flexi dragon'] = 49.99 # if this was already in the dictionary, this would override that value.
# product_cost['flexi dragon'] = product_cost.get('flexi dragon', 0) * .9
# print(product_cost['flexi dragon'])




######
# reminders of available dictionaries
# product_cost
# product_inventory
# vacation_packages

# 6. Iterating through keys

# for product in product_cost.keys():
#     print(product, product_cost[product])
#     product_cost[product] = product_cost[product] * .75
#     print(f'{product} ${product_cost[product]:.2f}')


# 7. Iterating through values 

# for price in product_cost.values():
#     print(price)

# for value in vacation_packages.values():
#     print(value)

# for package in vacation_packages.values():
#     print(package['cost'])

# 8. Iterating through items 

# for product, price in product_cost.items():
#     print(f'{product}  ${price:.2f}')


# for destination, package in vacation_packages.items():
#     print(f'{destination}:')
#     for key, value in package.items():
#         # \t adds a tab to the string
#         print(f'\t {key}: {value}')


# my_dictionary = dict()
# print(my_dictionary)

'''review
•You need to check which items are low in stock (less than 10 left).
•You need to update inventory when customers make purchases.
•You need to generate a full report of all stock available by iterating through all the data in a dictionary
•You need to add new products to the store easily.
'''

# for product, quantity in product_inventory.items():
#     # print(product, quantity)
#     if quantity < 10:
#         print(f' Time to reorder {product}, current stock: {quantity}')

# item = input('buy what? ')
# qty = int(input('How many? '))

if qty > product_inventory.get(item, 0):
    print("we don't have enough to fulfill that")
else:
    product_inventory[item] = product_inventory[item] - qty
    print(f'You bought {qty} {item} for a total of ${product_cost.get(item, 0) * qty:.2f}')

print()

# print(product_inventory)

# for product, count in product_inventory.items():
#     print(count, ' - ', product)

while True:
    item = input("Add what? ")
    # this exits the loop
    if item == 'quit':
        break

    qty = int(input("How many? "))
    price = float(input("Price: "))

    product_inventory[item] = qty
    product_cost[item] = price

    print(product_inventory)
    print(product_cost)
print('done')