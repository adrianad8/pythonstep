# Користувач вводить рядок англійською мовою. Порахуйте
# скільки в ньому голосних літер(aeuio)
# Виправіть помилки в коді


# text = input("Введіть рядок англійською мовою: ")

# count = 0
# for letter in text:
#     if letter in "aeiou":
#         count += 1

# print(f"Кількість голосних літер: {count}")


# Користувач вводить текст.
# Після чого запускається цикл і користувач вводить певне
# слово. Треба це слово в тексті замінити на верхній регістр.
# Цикл закінчується коли введено EXIT


# text = input("Enter a phrase: ")

# while True:
#     word = input("Enter a word from this text: ")

#     if word == "EXIT":
#         break

#     text = text.replace(word, word.upper())

#     print(text)


# Користувач вводить текст. Порахуйте скільки в ньому
# речень

text = input("Enter a text: ")

# count_dots = 0
# count_quest = 0
# count_excl = 0
# num_phrases = 0 # we don't need these because there's no +=

count_dots = text.count(".")
count_quest = text.count("?")
count_excl = text.count("!")

num_phrases = count_dots + count_quest + count_excl

print(f"There is {num_phrases} phrases.")
