import unittest

import board


def play_all(*moves):
    game = board.new_game()
    for row, col in moves:
        board.play(game, row, col)
    return game


class BoardTests(unittest.TestCase):
    def test_every_line_wins(self):
        wins = [[(i, j) for j in range(3)] for i in range(3)]
        wins += [[(i, j) for i in range(3)] for j in range(3)]
        wins += [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
        for squares in wins:
            grid = board.new_game()["grid"]
            for row, col in squares:
                grid[row][col] = "X"
            with self.subTest(squares=squares):
                self.assertEqual(board.winner(grid), "X")

    def test_empty_board_has_no_winner(self):
        self.assertIsNone(board.winner(board.new_game()["grid"]))

    def test_rejects_bad_moves(self):
        game = play_all((0, 0))
        for move in ((0, 0), (3, 0), (-1, 0)):
            with self.subTest(move=move), self.assertRaises(board.MoveError):
                board.play(game, *move)
        self.assertEqual(game["turn"], "O")

    def test_no_moves_after_a_win(self):
        game = play_all((0, 0), (1, 0), (0, 1), (1, 1), (0, 2))
        self.assertEqual(board.winner(game["grid"]), "X")
        with self.assertRaises(board.MoveError):
            board.play(game, 2, 2)

    def test_undo_restores_each_step(self):
        game = play_all((0, 0), (0, 1), (0, 2))
        board.undo(game)
        self.assertEqual(game["grid"][0], ["X", "O", " "])
        self.assertEqual(game["turn"], "X")
        board.undo(game)
        board.undo(game)
        self.assertEqual(game["grid"], board.new_game()["grid"])
        with self.assertRaises(board.MoveError):
            board.undo(game)

    def test_draw(self):
        game = play_all((0, 0), (0, 1), (0, 2), (1, 1), (1, 0),
                        (1, 2), (2, 1), (2, 0), (2, 2))
        self.assertTrue(board.is_full(game["grid"]))
        self.assertIsNone(board.winner(game["grid"]))


if __name__ == "__main__":
    unittest.main()
