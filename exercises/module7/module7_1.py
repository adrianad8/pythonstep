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


# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною
# Приклад роботи:
# ● ім’я_функції(7, “*”, True) – горизонтальна лінія з
# семи зірочок
# ● ім’я_функції(5, “|”, False) – вертикальна лінія з 5
# паличок


def line(length, symbol, is_horizontal):
    if is_horizontal is True:
        print(length * symbol)
    else:
        for i in range(length):
            print(symbol)


line(7, "*", True)
line(5, "|", False)


# У кінотеатрі діє акція, при купівлі від 4 квитків
# знижка 10%
# У кінотеатрі також є 2 види квитків:
# ● звичайний – 150 грн
# ● VIP – 250 грн
# Напишіть функцію яка повертає вартість замовлення
# Параметри:
# ● int – кількість квитків
# ● str – тип квитків(звичайний або VIP)
# Результат: float, вартість покупки
# З допомогою цієї функції(та можливо функцій з
# попередніх завдань) напишіть програму
# Програма має такі опції
# 1. показати ціни на квитки
# 2. купити квитки
# 3. вихід
# Користувач обирає варіант з меню поки не натисне
# вихід
# За потреби можете написати додаткові функції


def price_order(amount_ticket, type_ticket):
    if type_ticket == "Normal":
        price = 150
    elif type_ticket == "VIP":
        price = 250

    total = amount_ticket * price

    if amount_ticket >= 4:
        total = total * 0.9

    return total


while True:
    print("1.- Show prices")
    print("2.- Buy tickets")
    print("3.- Exit")

    option = int(input("Choose what to do: "))

    if option == 1:
        print("Normal tikcets: 150 hrivnia")
        print("VIP tickets: 250 hrivnia")
    elif option == 2:
        amount = int(input("How many tickets do you want?: "))
        type = input("What type of ticket do you want(Normal/VIP)?: ")

    #     total = price_order(amount_ticket, type_ticket)

    #     print(f"The total price is{total} hrivnia")

    # elif option == 3:
    #     break
