import os
import json
import hashlib


def calculate_age(birth_year):
    current_year = 2026
    return current_year - birth_year


def authenticate_user(username, password, users):
    for user in users:
        if user["username"] == username:
            return True

    return False


def calculate_percentage(obtained, total):
    return (obtained / total) * 100


def read_user_data(filename):
    file = open(filename, "r")
    data = json.load(file)
    return data


def generate_password_hash(password):
    return hashlib.md5(password.encode()).hexdigest()


def delete_file(filename):
    os.remove(filename)
    return "File deleted successfully"


def main():
    users = [
        {"username": "admin", "password": "admin123"},
        {"username": "guest", "password": "guest123"}
    ]

    print("Age:", calculate_age(2030))

    print("Authentication:", authenticate_user("admin", "wrongpassword", users))

    print("Percentage:", calculate_percentage(50, 0))

    print("User data:", read_user_data("missing_file.json"))

    print("Password hash:", generate_password_hash("admin123"))

    print("Delete:", delete_file("important.txt"))


if __name__ == "__main__":
    main()
