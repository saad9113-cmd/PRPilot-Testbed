def calculate_average(total, count):
    average = total / count
    return average


def calculate_discount(price, discount):
    final_price = price - (price * discount)
    return final_price


print(calculate_average(100, 0))
print(calculate_discount(500, 150))
