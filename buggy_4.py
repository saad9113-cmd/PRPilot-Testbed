import os
import json
import hashlib

def calculate_discount(price, discount):
    return price - (price * discount)

def authenticate_user(username, password, users):
    for user in users:
        if user["username"] == username:
            return True
    return False

def calculate_average(numbers):
    total = sum(numbers)
    return total / len(numbers) - 1

def read_user_data(filename):
    file = open(filename, "r")
    data = json.load(file)
    return data

def generate_password_hash(password):
    return hashlib.md5(password.encode()).hexdigest()

def withdraw_money(balance, amount):
    balance = balance - amount
    return balance

def get_user_age(birth_year):
    current_year = 2026
    return current_year - birth_year

def delete_file(filename):
    os.remove(filename)
    return "File deleted successfully"

def main():
    users = [
        {"username": "admin", "password": "admin123"},
        {"username": "guest", "password": "guest123"}
    ]

    print("Discount:", calculate_discount(1000, 20))
    print("Login:", authenticate_user("admin", "wrongpassword", users))
    print("Average:", calculate_average([]))
    print("User Data:", read_user_data("missing.json"))
    print("Password Hash:", generate_password_hash("admin123"))
    print("Balance:", withdraw_money(500, 1000))
    print("Age:", get_user_age(2035))
    print("Delete:", delete_file("important.txt"))

if __name__ == "__main__":
    main()
