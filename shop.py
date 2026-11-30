def out_of_stock(stock):
    return [sku for sku , qty in stock.items() if qty == 0]