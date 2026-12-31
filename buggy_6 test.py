import json

def calculate_average(numbers):
    total = 0

    for i in range(len(numbers) + 1):
        total += numbers[i]

    average = total / len(numbers)

    return average


def find_maximum(numbers):
    maximum = 0

    for num in numbers:
        if num > maximum:
            maximum = num

    return maximum


def get_user_details(name, age):
    user = {
        "name": name,
        "age": age,
        "is_adult": age > 18
    }

    return user


numbers = [10, 20, 30, 40, 50]

print("Average:", calculate_average(numbers))
print("Maximum:", find_maximum(numbers))

user = get_user_details("Sameer", 18)
print(json.dumps(user))
