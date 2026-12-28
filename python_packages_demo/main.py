
from shopping.shopping_cart import ShoppingCart

cart = ShoppingCart()
cart.add_item("Apples", 1.50, qty=3)
cart.add_item("Almond Milk", 3.75, qty=1)

print("Cart items:", cart.items)
print("Total:", cart.total())
