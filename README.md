# p1-order-tracker

A small command-line order tracker. It lets you add orders (item, quantity, price), list them, see the total revenue, and save them to a text file.

## Run

Activate the virtual environment, then start the program:

```
.\.venv\Scripts\Activate.ps1
python main.py
```

## Commands

| Command | What it does |
|---------|--------------|
| `add`   | Prompts for an order as `item,qty,price` (e.g. `pen,2,10`) and adds it |
| `list`  | Prints all orders, e.g. `pen x2 @ 10 = 20` |
| `total` | Prints the total revenue |
| `save`  | Saves the orders to `orders.txt` |
| `quit`  | Exits the program |

## Tests

```
pytest
```
