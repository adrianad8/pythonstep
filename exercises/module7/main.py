import string_utils


def solve_function(text):
    signs = string_utils.remove_signs(text)
    vowels = string_utils.count_vowels(signs)
    palindrom = string_utils.palindrom(signs)

    print(signs)
    print(vowels)
    print(palindrom)


if __name__ == "__main__":
    text = input("Enter a text: ")
    solve_function(text)
