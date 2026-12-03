def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount


def handle_line(stock, line):
    parts = line.split(":")
    if len(parts) != 2:
        raise ValueError("use the format 'product: amount'")
    product = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, product, amount)
    return (product, amount)


stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}

if __name__ == "__main__":
    sold = {}
    accepted = 0
    rejected = 0

    while True:
        line = input("Enter a sale: ")
        if line.strip().lower() == "done":
            break

        try:
            product, amount = handle_line(stock, line)
            sold[product] = sold.get(product, 0) + amount
            accepted += 1
            print(f"{line} -> sold")
        except ValueError as error:
            rejected += 1
            print(f"{line} -> {error}")
        except KeyError as error:
            rejected += 1
            print(f"{line} -> unknown product {error}")

    print(f"Accepted sales: {accepted}")
    print(f"Rejected sales: {rejected}")

    if not sold:
        print("Sold: none")
    else:
        print("Sold:")
        best_product = ""
        best_amount = 0
        for product, amount in sold.items():
            print(f"  {product}: {amount}")
            if amount > best_amount:
                best_amount = amount
                best_product = product
        print(f"Best seller: {best_product} ({best_amount} pieces)")

    out_of_stock = [product for product, pieces in stock.items() if pieces == 0]
    if out_of_stock:
        print(f"Out of stock: {', '.join(out_of_stock)}")
    else:
        print("Out of stock: none")
