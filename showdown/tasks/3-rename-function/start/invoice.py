from pricing import calc_total


def invoice_total(lines):
    return calc_total([line["price"] for line in lines], 0.21)
