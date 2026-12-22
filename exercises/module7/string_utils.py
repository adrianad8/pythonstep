# Напишіть власний модуль string_utils.py з наступними
# функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)
# Додатково у файлі string_utils.py напишіть код
# перевірки роботи функцій: користувач вводить назву
# функції та рядок, потрібно вивести результат.
# Ця перевірка не повинна запускатись при імпорті в
# іншому файл


def remove_signs(text):
    signs = ",.?!;:"
    result = ""

    for character in text:
        if character not in signs:
            result += character

    return result


# print(remove_signs("Hi! I'm Adriana, how are you ?"))


def count_vowels(text):
    vowels = "aeiou"
    count = 0
    for character in text:
        if character in vowels:
            count += 1

    return count


# print(count_vowels("dreamy by your hpuse"))


def palindrom(text):
    text = text.lower()
    if text == text[::-1]:
        return True
    else:
        return False


# print(palindrom("Anna"))
# print(palindrom("moon"))


if __name__ == "__main__":
    function = input("Enter the name of the function: ")
    text = input("Enter the text: ")

    if function == "remove_signs":
        print(remove_signs(text))

    if function == "count_vowels":
        print(count_vowels(text))

    if function == "palindrom":
        print(palindrom(text))

    else:
        print("This function doesn't exist")
