from tracker import Order, Tracker, load

def test_order_total():
    o = Order("pen", 3, 10)
    assert o.total() == 30

def test_add_order():
     t = Tracker()
     assert t.add_order(Order("pen", 0, 10)) == "Invalid quantity"

# add_order(Order("pen", 3, 10)) -> pen 3 added
def test_add_order_good():
     t = Tracker()
     assert t.add_order(Order("pen", 3, 10)) == "pen 3 added"

# empty tracker -> 0
def test_total_r_e():
     t = Tracker()
     assert t.total_revenue() == 0

# 2 orders
def test_total_r_2o():
     t = Tracker([Order("pen", 3, 10), Order("cup", 2, 5)])
     assert t.total_revenue() == 40

#load("no_such_file.txt") -> a Tracker whose total_revenue() is 0
def test_load_missing():
     t = load("no_such_file.txt")
     assert t.total_revenue() == 0


# 2 orders save & then load
def test_save_load():
    t = Tracker([Order("pen", 3, 10), Order("cup", 2, 5)])
    t.save("test_orders.txt")
    t = load("test_orders.txt")
    assert t.total_revenue() == 40