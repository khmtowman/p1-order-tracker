# order("pen", 3, 10) -> total be - 30 
class Order:
    def __init__(self, item, qty, price):
        self.item = item
        self.qty = qty
        self.price = price

    def total(self):
        return self.qty * self.price

    def __str__(self):
        return f"{self.item} x{self.qty} @ {self.price} = {self.total()}"

# save("orders.txt") on a Tracker holding Order("pen", 3, 10) -> 
class Tracker:
    def __init__(self, orders=None):
        if orders is None:
            orders = []
        self.orders = orders

    # add_order(Order("pen", 0, 10)) -> ? => "Invalid quantity"
    def add_order(self, order):
        if order.qty <= 0:
            return "Invalid quantity"
        else:
            self.orders.append(order)
        return f"{order.item} {order.qty} added"

    # Tracker().total_revenue() -> since Invalid quantity so revenue gives 0 since no order gets to be listed
    # a Tracker holding Order("pen", 3, 10) and Order("cup", 2, 5) -> 40
    def total_revenue(self):
        total_r = 0
        for order in self.orders:
            total_r += order.total()
        return total_r

    def save(self, path):
        with open(path, "w") as f:
            for order in self.orders:
                f.write(f"{order.item},{order.qty},{order.price}\n")

# load("orders.txt") with the file lines pen,3,10 and cup,2,5 -> a Tracker whose total_revenue() is 40
def load(path):
    orders = []
    try:
        with open(path, "r") as f:
            for line in f:
                line = line.strip().split(',')
                orders.append(Order(line[0], int(line[1]), int(line[2])))
    except FileNotFoundError:
        return Tracker()
    return Tracker(orders)



