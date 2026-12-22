# tick toe


board: list[list[str]] = [[" ", " ", " ", " ", " ", " ", " ", " ", " "]]


def user_choice(position):
    position_row = int(input("In which row do you want to put it: "))
    position_col = int(input("In which column do you want to put it: "))

    board[position_row - 1][position_col - 1] = "X"

    return board
