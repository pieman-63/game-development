# Game Development

A collection of small, terminal-based games built while learning Python
and exploring game development. This repository currently contains three
Python projects:

-   **Guessing Game** --- a number-guessing game with three rounds and a
    CSV-based score history.
-   **Simple Game** --- a turn-based, RPG-style combat game built with
    classes and character progression.
-   **Where's It in Pi?** --- a number-position game that challenges
    players to locate digit sequences in the first 10,000 digits of π.

The projects are independent. Each has its own entry point and should be
run from its own project directory.

> These projects are part of an ongoing learning process. The
> instructions below describe the repository's current layout and
> behaviour; packaging, automated tests and other improvements may be
> added as the projects develop.

------------------------------------------------------------------------

## Contents

-   [Requirements](#requirements)
-   [Getting started](#getting-started)
-   [Projects](#projects)
    -   [Guessing Game](#1-guessing-game)
    -   [Simple Game](#2-simple-game)
    -   [Where's It in Pi?](#3-wheres-it-in-pi)
-   [Running the games](#running-the-games)
-   [Data files](#data-files)
-   [Testing](#testing)
-   [Project structure](#project-structure)
-   [Troubleshooting](#troubleshooting)
-   [Learning goals](#learning-goals)

------------------------------------------------------------------------

## Requirements

-   **Python 3.10 or newer**
-   Git, if you want to clone the repository
-   A terminal or command prompt

The current projects use Python's standard library; no third-party
packages are required to run them.

Check your Python installation:

``` bash
python --version
```

On some systems, including Windows installations where the `python`
command is not configured, use:

``` bash
py --version
```

## Getting started

Clone the repository:

``` bash
git clone https://github.com/pieman-63/game-development.git
cd game-development
```

You can run each project directly with Python. A virtual environment is
optional for the current standard-library-only projects, but using one
keeps each project's environment isolated.

### Create and activate a virtual environment (optional)

Run these commands from the project directory you want to work in.

**Windows --- Git Bash:**

``` bash
python -m venv .venv
source .venv/Scripts/activate
```

**Windows --- PowerShell:**

``` powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

No dependency-installation command is currently needed because the games
use the Python standard library.

------------------------------------------------------------------------

## Projects

### 1. Guessing Game

A terminal-based number-guessing game. The player enters a name and
plays three rounds. In each round, the game chooses a random number from
1 to 100, inclusive, and the player keeps guessing until the number is
found.

**How it works**

-   Each round selects a new random number between 1 and 100.
-   The game counts the guesses made in each round.
-   Feedback tells the player whether a guess is too high or too low. It
    also gives stronger feedback when the guess is more than 30 away
    from the answer.
-   After three rounds, the game displays the total and average number
    of attempts.
-   The player's result is appended to `scores.csv`.
-   The menu provides access to a leaderboard and saved player history.

**Main files**

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `game/game.py`                      Runs the game and individual
                                      guessing rounds.

  `game/main.py`                      Displays the menu and routes the
                                      player's selection.

  `game/scores.py`                    Writes and reads score records in
                                      CSV format.

  `game/leaderboard.py`               Displays the leaderboard and player
                                      history.
  -----------------------------------------------------------------------

**Run it**

``` bash
cd guessing-game/game
python main.py
```

The game creates or appends to `scores.csv` in the current working
directory when a score is saved.

### 2. Simple Game

A terminal-based, turn-based RPG-style combat game. The player creates a
character, distributes stat points and encounters enemies that are
generated in relation to the player's level.

**Character attributes**

-   **Strength** --- contributes to base attack power.
-   **Defense** --- contributes to maximum HP and reduces incoming
    damage.
-   **Agility** --- affects dodging and escape chances.
-   **Intelligence** --- affects the chance of an enemy ambush.
-   **Luck** --- affects critical-hit chance and experience bonuses.

Character creation starts each attribute at a minimum of 1 and gives the
player a pool of 25 points to distribute.

**Gameplay features**

-   Player and enemy characters share a common `Character` base class.
-   Enemies are selected from several types, each with a distinct stat
    profile.
-   Enemy stats and experience rewards scale with the player's level.
-   Combat includes attacks, critical hits, dodging, defending, healing
    potions and escape attempts.
-   Enemies can sometimes call a backup enemy.
-   Intelligent enemies can sometimes ambush the player.
-   Winning battles grants experience and can improve a character's
    stats. Level-ups increase all five attributes and restore HP.
-   The player can rest between encounters, view stats and check their
    inventory.

**Main files**

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `main.py`                           Starts the game.

  `game/__init__.py`                  Marks `game` as a Python package.

  `game/character.py`                 Defines the shared character
                                      attributes and derived values.

  `game/player.py`                    Defines player progression,
                                      experience, healing, inventory and
                                      stat growth.

  `game/enemy.py`                     Defines enemies and the enemy
                                      factory.

  `game/combat.py`                    Implements combat actions and
                                      encounter rules.

  `game/game.py`                      Handles character creation, the
                                      main menu, resting and the game
                                      loop.
  -----------------------------------------------------------------------

**Run it**

``` bash
cd simple-game
python main.py
```

### 3. Where's It in Pi?

A terminal-based game built around the digits of π. The game presents a
sequence of digits and asks the player to estimate the sequence's first
position in π. Positions are counted from 1.

The project uses the first 10,000 digits of π. It can generate those
digits using a Chudnovsky-style calculation and save them locally for
later runs.

**Game modes**

-   **Classic** --- one challenge, followed by feedback and a score.
-   **Streak** --- continue through new challenges while meeting the
    selected difficulty's accuracy threshold.
-   **Attempts** --- try to identify a sequence's position with up to
    three guesses, without positional hints between attempts.

**Difficulty levels**

  Level      Sequence length   Score multiplier
  -------- ----------------- ------------------
  Easy           1--3 digits               1.0×
  Medium         4--6 digits               1.5×
  Hard          7--10 digits               2.5×
  Insane       11--20 digits               5.0×

Difficulty also changes the accuracy tolerance and the accuracy
threshold required to maintain a streak. Scores take positional
accuracy, sequence length, difficulty and (where applicable) streak into
account.

**Main files**

  -----------------------------------------------------------------------
  File                                Responsibility
  ----------------------------------- -----------------------------------
  `game.py/main.py`                   Starts the game and handles the
                                      main menu and mode selection.

  `game.py/config.py`                 Stores the digit count, data
                                      filename and difficulty settings.

  `game.py/pi_manager.py`             Generates π's digits and loads or
                                      saves the local digit file.

  `game.py/challenge.py`              Selects a digit sequence and
                                      determines its first position.

  `game.py/input_handler.py`          Handles difficulty selection and
                                      position guesses.

  `game.py/modes.py`                  Implements Classic, Streak and
                                      Attempts modes.

  `game.py/scoring.py`                Calculates score, accuracy and
                                      positional difference.

  `game.py/display.py`                Displays the game header and
                                      guidelines.

  `game.py/pi_digits.txt`             Local data file for the generated
                                      digits of π.
  -----------------------------------------------------------------------

**Run it**

``` bash
cd wheres-it-in-pi/game.py
python main.py
```

On the first run, the game may generate the digit data and save it as
`pi_digits.txt`. Later runs can load the saved file.

------------------------------------------------------------------------

## Running the games

From the repository root, the commands for each project are:

  -----------------------------------------------------------------------
  Project                             Commands
  ----------------------------------- -----------------------------------
  Guessing Game                       `cd guessing-game/game` then
                                      `python main.py`

  Simple Game                         `cd simple-game` then
                                      `python main.py`

  Where's It in Pi?                   `cd wheres-it-in-pi/game.py` then
                                      `python main.py`
  -----------------------------------------------------------------------

Run the commands from the specified directory. The current code uses
imports and data-file paths that assume the relevant project directory
is the working directory.

To leave a running game, use its menu exit option where available. To
deactivate an optional virtual environment, run:

``` bash
deactivate
```

## Data files

The games create or use local data files:

  -----------------------------------------------------------------------
  File                    Used by                 Purpose
  ----------------------- ----------------------- -----------------------
  `scores.csv`            Guessing Game           Stores player names,
                                                  total attempts and
                                                  average attempts.
                                                  Created when a score is
                                                  saved.

  `pi_digits.txt`         Where's It in Pi?       Stores the generated
                                                  digits of π so they can
                                                  be loaded on later
                                                  runs.
  -----------------------------------------------------------------------

These files are runtime data, not Python dependencies. Keep them in the
working directory used to run the relevant game.

## Testing

**Automated tests have not yet been added to the repository.** There is
therefore no project test suite or verified `pytest` command at this
stage.

For now, you can perform a basic manual check by launching each game
using the commands above and checking its main flow:

-   **Guessing Game:** play all three rounds, then open the leaderboard
    and player history. Check that a score is written to `scores.csv`.
-   **Simple Game:** create a character, inspect its stats, enter
    combat, try the available combat actions, and check that the main
    menu and exit option work.
-   **Where's It in Pi?:** open the guidelines, try each game mode and
    difficulty, and check that the game can generate and reload
    `pi_digits.txt`.

When an automated test suite is introduced, its setup and exact commands
should be documented here. A likely future choice is `pytest`, but it is
not a current project requirement.

## Project structure

The current repository is organised as three separate projects:

``` text
game-development/
│
├── guessing-game/
│   └── game/
│       ├── game.py
│       ├── leaderboard.py
│       ├── main.py
│       └── scores.py
│
├── simple-game/
│   ├── game/
│   │   ├── __init__.py
│   │   ├── character.py
│   │   ├── combat.py
│   │   ├── enemy.py
│   │   ├── game.py
│   │   └── player.py
│   └── main.py
│
├── wheres-it-in-pi/
│   └── game.py/
│       ├── challenge.py
│       ├── config.py
│       ├── display.py
│       ├── input_handler.py
│       ├── main.py
│       ├── modes.py
│       ├── pi_digits.txt
│       ├── pi_manager.py
│       └── scoring.py
│
├── .gitignore
├── LICENSE
└── README.md
```

The `game.py` entry shown under `wheres-it-in-pi` is currently a
**directory** containing the game's Python modules, despite its `.py`
name.

## Troubleshooting

**`python` is not recognised**

Check that Python is installed and available on your PATH. On Windows,
try `py --version` and run the game with `py main.py` instead.

**A module cannot be imported**

Make sure you changed into the correct project directory before running
the command. The current projects use project-local imports.

**A data file cannot be found**

Run the game from the directory specified in its run instructions. The
score and π data files use relative paths based on the current working
directory.

**The π game takes time to start**

If `pi_digits.txt` does not contain valid saved data, the game generates
the digits again. The initial generation can take longer than a normal
launch.

------------------------------------------------------------------------

## Learning goals

These projects provide practice with:

-   Python fundamentals, functions, loops and conditionals
-   Classes, objects, inheritance and object-oriented design
-   Random number generation and game mechanics
-   Input and output in terminal applications
-   Reading and writing CSV and text files
-   Mathematical calculations and the `decimal` module
-   Organising code across multiple modules
-   Git and GitHub version control

## Future improvements

Planned areas for continued development include:

-   Automated tests for game rules and calculations
-   More consistent input validation
-   Clearer separation between game logic and terminal presentation
-   Standardised Python packaging and imports
-   Expanded project-specific documentation

These are improvement goals, not features claimed to be complete.

------------------------------------------------------------------------

## Repository

<https://github.com/pieman-63/game-development>

This repository documents an ongoing journey of learning Python and game
development: **Build → Learn → Improve → Build again.**
