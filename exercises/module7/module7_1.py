# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з  лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази


def citate():
    print(
        "Don't let the noise of others' opinions\ndrown out your own inner voice. \n Steve Job"
    )


citate()
citate()
citate()

# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


delivery = calculate_delivery(1500)
print(delivery)


# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач


def get_positive_number(prompt):
    number = int(input(prompt))
    while number < 0:
        print("You need to put a positive value: ")
        number = int(input(prompt))

    return number


age = get_positive_number("Введіть ваш вік: ")
print("Ваш вік:", age)


# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def get_positive_number(prompt):
    number = int(input(prompt))
    while number < 0:
        print("You need to put a positive value: ")
        number = int(input(prompt))

    return number


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


order_price = get_positive_number("Enter the price of the order: ")


delivery = calculate_delivery(order_price)

total = order_price + delivery
print(f"The cost of the delivery: {delivery}")

print(f"The total price is: {total}")
