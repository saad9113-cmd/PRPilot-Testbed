def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers)


def get_user_name(user):
    return user["name"].upper()


def apply_discount(price, discount):
    final_price = price - (price * discount)
    return final_price


def find_even_numbers(numbers):
    even_numbers = []

    for i in range(1, len(numbers)):
        if numbers[i] % 2 == 0:
            even_numbers.append(numbers[i])

    return even_numbers


def main():
    print("Average:", calculate_average([]))

    user = {"age": 21}
    print("Username:", get_user_name(user))

    print("Discounted price:", apply_discount(100, 150))

    print("Even numbers:", find_even_numbers([2, 4, 6, 8]))


if __name__ == "__main__":
    main()
