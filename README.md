# hs26-appi-01

This is the repo of the Python Intermediate Course from November 28 and December 5.

It contains all the Python files included during the course and the model solutions of the exercises.

## Repo structure

The slides can be found in the `slides` folder. The `src` folder contains all the Python files written in the course.
The `model_solution` folder contains the model solutions.
The `extras` folder contains extra examples that are not part of the exercises.

### Mandelbrot

The exercise requires the user to find and install the missing packages via `uv`. The output is

![Mandelbrot Bild](mandelbrot.png)

### Model solutions

| File                                   | Exercise                                                |
| -------------------------------------- | ------------------------------------------------------- |
| `model_solution/simple_calculator.py`  | Warmup: a simple calculator                             |
| `model_solution/calculator_history.py` | Exercise 5: the calculator saves its history to a file  |
| `model_solution/bug_hunt_solution.py`  | Exercise 6: `src/bug_hunt.py` with the three bugs fixed |
| `model_solution/library.py`            | Exercise 7: your own classes                            |
| `model_solution/weather_report.py`     | Exercise 8: reads the API key from `NINJA_API_KEY`      |

Run them from the root of the repo, for example `uv run model_solution/library.py`.

### Extras

`extras/wordle.py` is Wordle in the terminal.
It uses a class and downloads its word list with `requests`, so it fits the chapters on object-oriented programming and web resources.
Start it with `uv run extras/wordle.py`.

### Quiz

A quiz about slides 1 to 59.

First get a copy of this repo.
Clone it into a normal folder, not into a folder that is already a Git repository:

```
git clone git@github.com:fibbo/hs26-appi-01.git
cd hs26-appi-01
```

If your SSH key is not set up yet, use `git clone https://github.com/fibbo/hs26-appi-01.git` instead.
If you cloned the repo before, run `git pull` inside it to get the newest version.

Then start the quiz with

```
uv run src/quiz.py
```

The first `uv run` creates the environment with all the packages the quiz needs.

Use `uv run src/quiz.py -n 10` for only 10 random questions.
The questions are in `src/quiz_questions.toml`.

## Terminal cheat sheet

Most commands are the same on macOS, Linux and Windows.
For Windows we use PowerShell, the default terminal in Windows 10 and 11 and in VS Code.
The commands that are different on Windows are in their own table at the end.

### Same on all systems

| Command                                      | What it does                                            |
| -------------------------------------------- | ------------------------------------------------------- |
| `pwd`                                        | Show the folder you are in                              |
| `ls`                                         | List the files in the current folder                    |
| `cd src`                                     | Go into the folder `src`                                |
| `cd ..`                                      | Go one folder up                                        |
| `cd ~`                                       | Go to your home folder                                  |
| `mkdir docs`                                 | Create the folder `docs`                                |
| `cat README.md`                              | Show the content of a file                              |
| `cp main.py backup.py`                       | Copy a file                                             |
| `mv old.py new.py`                           | Move or rename a file                                   |
| `rm old.py`                                  | Delete a file (it does not go to the trash)             |
| `clear`                                      | Clear the terminal                                      |
| Ctrl-C                                       | Stop the program that is running                        |
| `uv init --no-package`                       | Create a new project in the current folder              |
| `uv run main.py`                             | Run a file in the environment of the project            |
| `uv run python`                              | Open a Python shell in the environment                  |
| `uv add numpy`                               | Install a package and add it to `pyproject.toml`        |
| `uv remove numpy`                            | Uninstall a package and remove it from `pyproject.toml` |
| `uv sync`                                    | Create `.venv` again with the versions from `uv.lock`   |
| `uv tree`                                    | Show the installed packages                             |
| `uv self update`                             | Update uv                                               |
| `git config --global user.name "Ada"`        | Tell Git your name (once per computer, same for email)  |
| `git init`                                   | Create a new repository in the current folder           |
| `git clone <url>`                            | Download a repository into a new folder                 |
| `git status`                                 | Show what changed and what is staged                    |
| `git diff`                                   | Show the changes that are not staged yet                |
| `git diff --staged`                          | Show the changes that are staged                        |
| `git add <file>`                             | Stage a file for the next commit                        |
| `git commit -m "..."`                        | Save the staged changes as a commit                     |
| `git log --oneline`                          | Show the history                                        |
| `git remote add origin <url>`                | Connect your repository to one on GitHub                |
| `git push -u origin main`                    | Upload your commits the first time                      |
| `git push`                                   | Upload new commits                                      |
| `git pull`                                   | Download new commits                                    |
| `ls ~/.ssh`                                  | Check if you already have an SSH key                    |
| `ssh-keygen -t ed25519 -C "ada@example.com"` | Create a new SSH key                                    |
| `cat ~/.ssh/id_ed25519.pub`                  | Show your public key to copy it to GitHub               |
| `ssh -T git@github.com`                      | Test the connection to GitHub                           |

### Different on Windows

| What it does                                | macOS / Linux                                                        | Windows (PowerShell)                                                                  |
| ------------------------------------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| Install uv                                  | `curl -LsSf https://astral.sh/uv/install.sh \| sh`                   | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` |
| Start Python without uv                     | `python3`                                                            | `python` or `py`                                                                      |
| Activate the environment                    | `source .venv/bin/activate` (fish: `source .venv/bin/activate.fish`) | `.venv\Scripts\Activate.ps1` (cmd.exe: `.venv\Scripts\activate.bat`)                  |
| List also hidden files (`.git`, `.venv`)    | `ls -a`                                                              | `ls -Force`                                                                           |
| Delete a folder with everything in it       | `rm -r folder`                                                       | `Remove-Item -Recurse folder`                                                         |
| Separator in paths                          | `src/quiz.py`                                                        | `src\quiz.py` (`src/quiz.py` also works)                                              |
| Your home folder (`~`)                      | `/Users/ada` (macOS), `/home/ada` (Linux)                            | `C:\Users\ada`                                                                        |
| Find where a program is installed           | `which uv`                                                           | `Get-Command uv`                                                                      |
| Open the current folder in the file browser | `open .` (macOS), `xdg-open .` (Linux)                               | `explorer .`                                                                          |

With `uv run` you do not need to activate the environment.
If PowerShell says "running scripts is disabled on this system" when you activate it, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

In the old Windows terminal cmd.exe many commands are different, for example `dir` instead of `ls`, `type` instead of `cat` and `cls` instead of `clear`.
Use PowerShell instead.
