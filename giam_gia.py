def discounted_price(price, percent):
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")
    rounded = price * (100 - percent) // 100000 * 1000
    return max(rounded, 1000)


def apply_discount_in_place(prices, percent):
    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)


def discounted_copy(prices, percent):
    return [discounted_price(price, percent) for price in prices]


def total_after_discount(prices, percent):
    total = 0
    for price in prices:
        total += discounted_price(price, percent)
    return total


prices = [259000, 99000, 1490000, 1500]
print("Giá 259.000đ giảm 15%:", discounted_price(259000, 15))
preview = discounted_copy(prices, 15)
print("Xem trước:", preview, "| giá gốc:", prices)
print("Tổng nếu mua mỗi món một cái:", total_after_discount(prices, 15))
print("Áp dụng tại chỗ trả về:", apply_discount_in_place(prices, 15))
print("Giá sau khi áp dụng:", prices)
print("Gian hàng trống:", discounted_copy([], 15), total_after_discount([], 15))
try:
    discounted_copy(prices, 95)
except ValueError as error:
    print("Giảm 95%:", error)
