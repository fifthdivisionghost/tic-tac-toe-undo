import board


def main():
    game = board.new_game()
    print("Enter a row and column such as 2 3, or u to undo, q to quit.")
    while True:
        print()
        print(board.render(game["grid"]))
        champion = board.winner(game["grid"])
        if champion or board.is_full(game["grid"]):
            print(f"\n{champion} wins!" if champion else "\nIt is a draw.")
            break
        move = input(f"\n{game['turn']} to move: ").strip().lower()
        if move == "q":
            break
        try:
            if move == "u":
                board.undo(game)
            else:
                row, col = map(int, move.split())
                board.play(game, row - 1, col - 1)
        except ValueError:
            print("Type two numbers, such as 2 3.")
        except board.MoveError as error:
            print(f"Not allowed: {error}.")


if __name__ == "__main__":
    main()
