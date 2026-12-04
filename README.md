# hs26-appi-01

This is the repo of the Python Intermediate Course from November 28 and December 5.

It contains all the Python files included during the course and will be updated with the model solutions at the end of the course.

## Repo structure

The slides can be found in the `slides` folder. The `src` folder contains all the Python files written in the course.

### Mandelbrot

The exercise requires the user to find and install the missing packages via `uv`. The output is 

![Mandelbrot Bild](mandelbrot.png)
### Quiz

A quiz about slides 1 to 59.
Start it with

```
uv run src/quiz.py
```

Use `uv run src/quiz.py -n 10` for only 10 random questions.
The questions are in `src/quiz_questions.toml`.
