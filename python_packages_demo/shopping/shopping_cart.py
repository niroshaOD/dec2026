
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty=1):
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0")
        if price < 0:
            raise ValueError("Price cannot be negative")

        for item in self.items:
            if item["name"] == name:
                item["qty"] += qty
                item["price"] = price
                return

        self.items.append({"name": name, "price": price, "qty": qty})

    def remove_item(self, name):
        self.items = [item for item in self.items if item["name"] != name]

    def total(self):
        return sum(item["price"] * item["qty"] for item in self.items)

    def summary(self):
        lines = [
            f"{item['name']} x{item['qty']} @ ${item['price']:.2f} = ${item['price'] * item['qty']:.2f}"
            for item in self.items
        ]
        lines.append(f"Total: ${self.total():.2f}")
        return "\n".join(lines)
