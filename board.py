"""Tic-tac-toe on a 2-D list, with undo built on deep copies."""
import copy

EMPTY = " "


class MoveError(Exception):
    pass


def new_game():
    return {"grid": [[EMPTY] * 3 for _ in range(3)], "turn": "X", "history": []}


def play(game, row, col):
    """Place the current player's mark and pass the turn."""
    if winner(game["grid"]) or is_full(game["grid"]):
        raise MoveError("the game is over")
    if not (0 <= row < 3 and 0 <= col < 3):
        raise MoveError("row and column must be from 1 to 3")
    if game["grid"][row][col] != EMPTY:
        raise MoveError("that square is taken")
    # A shallow copy would share the rows, so later moves would change history.
    game["history"].append(copy.deepcopy(game["grid"]))
    game["grid"][row][col] = game["turn"]
    game["turn"] = other(game["turn"])


def undo(game):
    if not game["history"]:
        raise MoveError("nothing to undo")
    game["grid"] = game["history"].pop()
    game["turn"] = other(game["turn"])


def other(player):
    return "O" if player == "X" else "X"


def lines(grid):
    rows = [row[:] for row in grid]
    cols = [[grid[i][j] for i in range(3)] for j in range(3)]
    diagonals = [[grid[i][i] for i in range(3)], [grid[i][2 - i] for i in range(3)]]
    return rows + cols + diagonals


def winner(grid):
    for a, b, c in lines(grid):
        if a == b == c != EMPTY:
            return a
    return None


def is_full(grid):
    return all(cell != EMPTY for row in grid for cell in row)


def render(grid):
    return "\n---+---+---\n".join(" " + " | ".join(row) for row in grid)
