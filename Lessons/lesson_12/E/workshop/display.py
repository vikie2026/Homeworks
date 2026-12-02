# E: Move show_order here and import the shared row calculation.
from costs import line_cost
def show_order(order):
    if not order:
        print("No items")
    for row in order:
        print(row["item"], row["quantity"], line_cost(row))


