def print_board(b):
    print(f" {b[0][0]} | {b[0][1]} | {b[0][2]} ")
    print("---+---+---")
    print(f" {b[1][0]} | {b[1][1]} | {b[1][2]} ")
    print("---+---+---")
    print(f" {b[2][0]} | {b[2][1]} | {b[2][2]} ")


def main():
    board = [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

    player1 = "X"
    player2 = "O"
    current_player = player1

    for turn in range(9):
        print_board(board)
        print(f"\nPlayer {current_player}'s turn.")

        while True:
            try:
                row = int(input("Enter row (1-3): ")) - 1
                col = int(input("Enter column (1-3): ")) - 1

                if row < 0 or row > 2 or col < 0 or col > 2:
                    print("Please enter numbers from 1 to 3.")
                elif board[row][col] != " ":
                    print("That spot is already taken. Try again.")
                else:
                    board[row][col] = current_player
                    break

            except ValueError:
                print("Please enter a number.")

        winner = False

        for row in board:
            if row[0] == row[1] == row[2] != " ":
                winner = True

        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != " ":
                winner = True

        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != " ":
            winner = True

        if board[0][2] == board[1][1] == board[2][0] != " ":
            winner = True

        if winner:
            print_board(board)
            print(f"\nPlayer {current_player} wins!")
            return

        if current_player == player1:
            current_player = player2
        else:
            current_player = player1

    print_board(board)
    print("Cat's game! There is no winner to this game")


if __name__ == "__main__":
    main()
