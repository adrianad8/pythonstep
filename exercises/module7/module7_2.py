# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку


# def show_list(items, heading):
#     if len(items) == 0:
#         print("This is an empty list")
#     else:
#         print(heading)
#         for item in items:
#             print("    " , item )


# приклад використання
# products = ["Молоко", "Хліб", "Яйця", "Сир"]
# show_list(products, "Вміст кошика")


# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді


# def find_names(names, letter):
#     correct_names = []

#     for name in names:
#         if name[0].lower() == letter.lower():
#             correct_names.append(name)

#     return correct_names


# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names(names, "а")

# print(filtered_names)


# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції


# def remove_elem(list, str):

#     if str in list:
#         list.remove(str)


# glasses = ["meta", "rayban", "swrwovski", "dior"]

# remove_elem(glasses, "rayban")

# print(glasses)


# Напишіть програму для плейлисту
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● показати плейлист(фактично вже написана в
# завданні 1)
# ● отримати назву пісні від користувача,
# Додаткові вимоги
# ● регістр назви пісні немає значення, можете
# зберігати все малими літерами
# ● якщо треба показати порожній плейлист, то
# виведіть повідомлення що плейлист порожній
# ● якщо користувач хоче додати пісню яка вже є в
# плейлисту, то не додавати а вивести відповідне
# повідомлення
# ● якщо користувач хоче видалити пісню якої
# немає в плейлисту, то вивести повідомлення
# про це
# Скористайтесь шаблоном


import random


def show_options():
    print("1.- Show the playlist")
    print("2.- Add a song")
    print("3.- Delete a song")
    print("4.- Find a song")
    print("5.- Shuffle the song")
    print("6.- Exit")


def show_playlist(playlist):
    print("1.- Show the playlist")
    print("Show options")


def get_song():
    print("Show options")


def add_song(playlist, song):
    print("Add a song")
    print("Show options")


def remove_song(playlist, song):
    print("Delete a song")
    print("Show options")


def find_songs(playlist, part):
    print("Find a song")
    print("Show options")


def shuffle_playlist(playlist):
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")
    print("Show options")


playlist = []

while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()

    # TODO: основна частина програми
