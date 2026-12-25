<div align="center">

# ❌ Tic-Tac-Toe with Undo

**Two-player tic-tac-toe in the terminal, with unlimited undo built on deep copies.**

<a href="https://github.com/fifthdivisionghost/tic-tac-toe-undo/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/tic-tac-toe-undo/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-f87171?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-f87171?style=flat-square">

<img src="assets/demo.svg" alt="Tic-Tac-Toe with Undo running in a terminal">

</div>

## ✨ Features

- Two players on one keyboard, with win and draw detection
- Undo as many moves as you like, back to the empty board
- Refuses taken squares, positions off the board and moves after a win

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/tic-tac-toe-undo.git
cd tic-tac-toe-undo
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`2-D lists` · `Diagonals and transpose` · `copy.deepcopy` · `Custom exceptions` · `Stacks`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`board.py`](board.py) | The logic, with no input or printing |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`test_board.py`](test_board.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
