from tracker import Order, Tracker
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