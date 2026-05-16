#Lists program in python -> Amazon shopping cart


cart = ["Laptop", "Keyboard", "Mouse",
        "Headphones", "Monitor"]

#indexing

print(f"First item: {cart[0]}")
print(f"First item: {cart[1]}")


print(f"First item: {cart[-1]}")
print(f"First item: {cart[-2]}")

#slicing
print(f"First 3 items: {cart[0:3]}")

#append at the end of list
cart.append("Laptop bag")

#remove last item
cart.pop()

#remove any item
cart.remove("Mouse")

#insert at an index
cart.insert(2, "Mouse")

#sorting
cart.sort()

#looping
for item in cart:
    print(item)

#list comprehension
cart2 = [item for item in cart]

cart3 = [item.upper() for item in cart]






















