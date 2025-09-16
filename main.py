from typing import List, Tuple

# Product type: (Product ID, Price, Stock Quantity)
Product = Tuple[str, float | str, int]


def process_stock(product_list: List[Product]) -> tuple[float, list[str]]:
    """
    Process stock information for a list of products.

    Args:
        product_list (List[Product]): A list of products, where each product is represented
            as (product_id, price, quantity).

    Returns:
        tuple[float, list[str]]: (total value of stock, list of out-of-stock product IDs)
    """
    total_value: float = 0.0
    out_of_stock_items: list[str] = []

    for product_id, price, quantity in product_list:
        # Ensure price is float
        try:
            price = float(price)
        except ValueError:
            print(f"Invalid price for {product_id}, treating as 0")
            price = 0.0

        # Ensure stock is non-negative
        if quantity < 0:
            print(f"Negative stock for {product_id}, treating as 0")
            quantity = 0

        # Calculate stock value
        stock_value = price * quantity
        total_value += stock_value

        # Track out-of-stock items
        if quantity == 0:
            out_of_stock_items.append(product_id)

    return total_value, out_of_stock_items


if __name__ == "__main__":
    # Example data
    products: List[Product] = [
        ("p001", 150.00, 5),
        ("p002", 200.00, 0),
        ("p003", 50.50, 10),
        ("p004", "99.99", 3),   # string input handled
        ("p005", 300.00, 0),
        ("p006", 75.00, -1),    # negative stock handled
    ]

    stock_value, low_stock = process_stock(products)

    print(f"Total value of all stock: {stock_value}")
    print(f"Out of stock products: {low_stock}")