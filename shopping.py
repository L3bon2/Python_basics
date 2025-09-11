cart = [] #item storage
n = int(input("Enter the number of items: "))

for x in range(n):
    item = input("Enter item to add to the cart: ")
    cart.append(item) #add item
    print(cart) #print all items within the cart

while True:
    choice = input("Do you wanna add any othe item in the cart?: ")
    if choice == 'yes':
        item = input("Enter the item you wanna add: ")
        cart.append(item) # add item
        print(f"Current cart content are {cart}")
    else:
        break #stop the loop

print(f"Your final content are {cart}")
