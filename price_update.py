from itertools import product

price = {"Iphone":500, "Ipad":400}
new_price = {"Iphone":700, "Ipad":800, "Imac":1200} # here we have the new price
price.update(new_price)
print(price)

# how can we pop out a price from the new price list?
new_price.pop("Iphone") # helps pop out the item from the list
print(new_price)

print(new_price.values()) # helps prints the values of the items in the new updated list
# dict_values([800, 1200])

#How to create sets, this is called uniqueness. We use the "set" when we want to avoid the repeated values
numbers = set([1,2,3,4,1,2,3,5]) # these types of functions are called "set"
# can  be presented this way too {1,2,3,4,1,2,3,5}
print(numbers)
# the set helps to not repeat the repeated values {1, 2, 3, 4, 5}

names = {"jOHN","jOHN", "lE bON"} # same thing as "set"
print(names)

names = {"jOHN","jOHN", "lE bON", 45, 4.8, True, 50} # it can contain multiple types of data
print(45 in names) # this is to check if the value exits in the list or dictionary

setA = {1,2,3,4,5,6,78,2,3,45}
setB = {1,2,3,4,5,4,5}
print(setA | setB) #This returns all the values from both sets. Union
print(setA.union(setB)) # Union

print(setA & setB) # this is intersection

print(setA - setB) #
print(setA.difference(setB))

# this command removes an item from a list of bunch of items
Products = ["phone","smartwatch","tablet","iphone13","iphone12"]
remove_item = input("Enter the product to remove: ")
Products.remove(remove_item)
print(Products)


products = ["phone","smartwatch","tablet","iphone13","iphone12"]
print(f"Current list of item: {products}")
add_item = input("Enter a prod name:")
add_after = input(f"After which product do you want to place your item:{add_item} ")

index = products.index(add_after)
print(index)
Products.insert(index+1, add_item)

print(f"Current list of item is: {products}")