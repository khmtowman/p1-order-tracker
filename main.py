# start: make ONE tracker t
# repeat forever:
#    ask for a command
#    quit?   -> stop the program
#    empty?  -> ask again
#    add?    -> ask for pen,2,10 -> build Order -> t.add_order -> print the result
#    (anything else: ask again)

from tracker import Tracker, Order

# to end program by typing quit in terminal/cmd
t = Tracker()
while True:
    terminal = input(">")
    if terminal == "quit":
        break
    if terminal == '':
        continue
    if terminal == "add":    # # type "add", then pen,2,10 -> pen 2 added
        details = input(">")  
        parts = details.split(",")  
        order = Order(parts[0], int(parts[1]), int(parts[2]))
        result = t.add_order(order)
        print(result)
    if terminal == "list":   # # add pen,2,10 then list -> pen x2 @ 10 = 20
        for order in t.orders:
            print(order)    ## print -> pen x 2 @ 10 =20
    if terminal == "total":
        print(t.total_revenue())

    # add pen,2,10 then save -> Saved
    if terminal == "save":
        t.save("orders.txt")
        print("Saved")
        # left: README; GitHub repo + push