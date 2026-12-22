import sqlite3


def divide_numbers(a, b):
    return a / b


def get_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return users[0]


def calculate_total(prices, tax):
    total = sum(prices)
    return total + tax / 100


def withdraw_money(balance, amount):
    if amount < balance:
        balance = balance - amount
    return balance


def search_user(username):
    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    query = "SELECT * FROM users WHERE username = '" + username + "'"
    cursor.execute(query)

    result = cursor.fetchone()
    connection.close()

    return result


def main():
    print("Division:", divide_numbers(100, 0))

    users = [
        {"id": 1, "name": "John"},
        {"id": 2, "name": "David"}
    ]

    print("User:", get_user(users, 10))

    print("Total:", calculate_total([100, 200], 10))

    print("Balance:", withdraw_money(500, 500))

    print("Search:", search_user("admin"))


if __name__ == "__main__":
    main()
