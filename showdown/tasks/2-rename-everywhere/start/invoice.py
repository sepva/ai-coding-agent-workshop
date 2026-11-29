from pricing import calc_total as total


def invoice_total(lines):
    return total([line["price"] for line in lines], 0.21)
