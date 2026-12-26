# FLAMES game

A small Tkinter app for the playground game FLAMES:
**F**riends, **L**ove, **A**ffection, **M**arriage, **E**nemy, **S**iblings.

## How the game works

1. Write the two names and cross out the letters they share, one for one.
2. Count the letters that are left.
3. Count round the word FLAMES by that number and cross out the word you land on.
   Keep going from there until one word is left. That is the answer.

## Run it

You only need Python 3 (on Ubuntu also run `sudo apt install python3-tk`).

```bash
python flames_app.py
```

Type both names and press **Submit** or **Enter**. Press **Clear** to start again.

## Tests

```bash
python -m unittest discover -s tests
```

## Files

| File | What it is |
| --- | --- |
| `flames_app.py` | The window |
| `flames.py` | The game logic, with no GUI, so it can be tested |
| `tests/` | Unit tests |
