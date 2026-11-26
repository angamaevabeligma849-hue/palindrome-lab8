def calculate_discount(price: float, discount: float) -> float:
    """
    Рассчитывает итоговую цену товара с учетом скидки.
    """
    if not isinstance(price, (int, float)) or not isinstance(discount, (int, float)):
        raise TypeError("Цена и скидка должны быть числами.")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной.")
    if discount < 0 or discount > 100:
        raise ValueError("Скидка должна быть в диапазоне от 0 до 100 процентов.")
    final_price = price * (1 - discount / 100)
    return round(final_price, 2)

if __name__ == "__main__":
    print(f"100 руб со скидкой 10% = {calculate_discount(100, 10)}")
    print(f"250 руб со скидкой 20% = {calculate_discount(250, 20)}")