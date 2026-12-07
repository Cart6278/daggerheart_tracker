# Daggerheart Fear Tracker

A hardware-independent Fear/Hope tracker for the Daggerheart tabletop RPG system. Built with Python and Pygame, designed to run on a laptop during development and deploy to a Raspberry Pi with a small display and physical buttons.

## Design Philosophy

Three core principles guide every decision:

- **Hardware-agnostic core** — game logic and animation logic contain zero hardware references
- **Config-driven layout** — all dimensions, colors, and input mappings live in `config.py`
- **Keyboard-first development** — the app runs fully on a laptop so development and testing happen before any hardware exists

## Project Structure

```text
daggerheart_tracker/
├── main.py                  # Entry point — initialises Pygame, wires everything together
├── config.py                # ALL display dimensions, colors, input mappings, game rules
├── core/
│   ├── game_state.py        # Fear/Hope values, rules, min/max limits
│   └── input_handler.py     # Translates button presses into game actions
├── display/
│   ├── renderer.py          # Draws the full scene each frame
│   ├── gem_animator.py      # Sprite sheet loading, frame stepping, animation state
│   ├── layout.py            # Computes screen regions dynamically from window size
│   └── menu.py              # Startup menu for display settings (grayscale, Fear only)
├── assets/                  # Optional — not in the repo yet (see note below)
│   ├── sprites/
│   │   ├── fear_gem.png     # Fear gem sprite sheet (all animation frames in one PNG)
│   │   └── hope_gem.png     # Hope gem sprite sheet
│   └── fonts/
│       └── pixel_font.ttf   # Pixel-style font for the counter display
├── .vscode/
│   └── launch.json          # VSCode Run and Debug configurations
└── tests/
    ├── test_config.py       # Unit tests for color mode switching
    ├── test_game_state.py   # Unit tests for game logic (no Pygame required)
    └── test_input.py        # Unit tests for input translation
```

> **Assets are optional.** The `assets/` folder doesn't exist yet. Without it, the app draws
> simple gem shapes and uses the system monospace font. Add the files at the paths shown
> above and they're picked up automatically.

## Screen Layout

```text
┌─────────────────────────────────────────────────────────┐
│                                                         │
│   F E A R                         H O P E               │
│                                                         │
│      7    ◄────── counter ────────►    4                │
│                                                         │
│  ◆ ◆ ◆ ◆ ◆ ◆                  ◆ ◆ ◆ ◆ ◇ ◇               │
│  ◆ ◇ ◇ ◇ ◇ ◇                                            │
│                                                         │
│      ↑/↓ Fear   →/← Hope   [R] Reset   [Q] Quit         │
└─────────────────────────────────────────────────────────┘

◆ = filled gem (animated on change)
◇ = empty gem slot (static, dimmed)
```

The display is split into two vertical halves — Fear (left, green) and Hope (right, blue). Each half shows a label, a large numeric counter, and a grid of gems: up to 12 for Fear and up to 6 for Hope. Gems fill left to right, up to 6 per row, and the grid drops to fewer columns if the window gets narrow. The layout recalculates automatically when the window is resized.

In **Fear only** mode, the Hope half is hidden and the Fear tracker fills the whole screen.

---

## Setup

### 1. Prerequisites

- Python 3.12 or later — [python.org](https://www.python.org/downloads/)
- VSCode with the **Python** extension installed

### 2. Create a virtual environment

Open the project folder in VSCode, then open the integrated terminal (`Ctrl+`` `).

**Windows** (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

> **Windows Defender note:** If you see a `Permission denied` error on `.venv\Scripts\python.exe`,
> add the project folder to Windows Defender's exclusion list:
> **Windows Security → Virus & threat protection → Exclusions → Add folder**
> then re-run the commands above.

**macOS** (Terminal, using Homebrew):

First, ensure Python is installed via Homebrew:
```bash
brew install python
```

Then create and activate the virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Select the interpreter in VSCode

1. Open the Command Palette (`Ctrl+Shift+P` on Windows, `Cmd+Shift+P` on macOS) and type `Python: Select Interpreter`
2. Choose the entry showing `.venv`:
   - Windows: `Python 3.x.x ('.venv': venv) .\.venv\Scripts\python.exe`
   - macOS: `Python 3.x.x ('.venv': venv) ./.venv/bin/python`

The status bar at the bottom of VSCode will update to show the active interpreter.

---

## Running the App

### Via Run and Debug (recommended)

1. Press `Ctrl+Shift+D` (`Cmd+Shift+D` on macOS) to open the Run and Debug panel
2. Select a configuration from the dropdown:
   - **Run Daggerheart Tracker** — launches `main.py`
   - **Run Tests** — runs `pytest` across the `tests/` folder
3. Press `F5` to start

### Via terminal

```bash
python main.py
```

### Startup menu

When the app starts, it shows a **Display Settings** menu:

| Option | What it does |
| --- | --- |
| Grayscale Mode | Switches to a black, gray and white palette for e-ink / liquid-ink displays |
| Fear Only | Hides the Hope tracker so Fear fills the whole screen. The Hope keys and buttons are turned off |
| Start Game | Opens the tracker with the chosen settings |

Use `↑`/`↓` (or `W`/`S`) to move between options, `←`/`→` (or `A`/`D`) to turn a setting off or on, and `Enter` or `Space` on **Start Game** to begin.

The menu's starting values come from `GRAYSCALE_MODE` and `HIDE_HOPE` in `config.py`. To skip the menu and use those values directly, set `SHOW_STARTUP_MENU = False`.

---

## Keyboard Controls

| Key | Alternative | Action |
| --- | --- | --- |
| `↑` | `W` | Add Fear |
| `↓` | `S` | Subtract Fear |
| `→` | `D` | Add Hope |
| `←` | `A` | Subtract Hope |
| `R` | | Reset both to 0 |
| `Q` | | Quit |

---

## Configuration

All configuration lives in `config.py`. This is the **only file that changes** when swapping hardware.

Key settings:

```python
SCREEN_WIDTH  = 800     # Starting window width (resizable during development)
SCREEN_HEIGHT = 480     # Starting window height
FULLSCREEN    = False   # Set True on Pi
RESIZABLE     = True    # Allow window resizing on laptop; set False on Pi

GEM_SCALE     = 3       # Pixel art scale multiplier (gem size auto-fits the window)
GEM_COLS_MAX  = 6       # Gems per row; drops by 2 at a time as the window narrows

FEAR_MAX      = 12      # Daggerheart standard maximum
HOPE_MAX      = 6       # Daggerheart standard maximum

GRAYSCALE_MODE    = False  # Set True for e-ink / liquid-ink displays
HIDE_HOPE         = False  # Set True to show only the Fear tracker
SHOW_STARTUP_MENU = True   # Show the Display Settings menu on launch

USE_GPIO      = False   # Set True on Raspberry Pi
```

Colors for both the normal and grayscale palettes are also defined in `config.py`.

> **Window resizing:** The layout recalculates whenever the window is resized, so gem grids,
> counters, and labels always scale and reposition correctly. No manual size changes needed.

---

## Running Tests

The core game logic has no Pygame or GPIO dependencies and can be unit tested on any machine:

```bash
python -m pytest tests/
```

---

## Code Formatting

The project uses [Black](https://black.readthedocs.io/) to format code. Black is listed in `requirements.txt`, so it's installed during setup.

With the virtual environment activated, run:

```bash
black .            # format every Python file in the project
black --check .    # only list files that would change (no edits)
```

### Format on save in VSCode

1. Install the **Black Formatter** extension (`ms-python.black-formatter`)
2. Add the following to your VSCode `settings.json`:

```json
"[python]": {
  "editor.defaultFormatter": "ms-python.black-formatter",
  "editor.formatOnSave": true
}
```

---

## Sprite Sheet Specifications

Sprite assets are optional during development — the renderer draws fallback gem shapes automatically when no PNG files are found in `assets/sprites/`.

| Property | Specification |
| --- | --- |
| Native frame size | 32×32 pixels per frame |
| Sheet layout | Frames left-to-right in a single row |
| Frame count | 8 frames per animation |
| Sheet dimensions | 256×32 pixels |
| File format | PNG with transparency (RGBA) |
| Scaling method | Nearest-neighbor (preserves pixel art look) |

The vanish animation is the appear animation played in reverse — no separate asset needed.

---

## Hardware Deployment (Raspberry Pi)

1. Set `USE_GPIO = True` and `RESIZABLE = False` and `FULLSCREEN = True` in `config.py`
2. Update `SCREEN_WIDTH` / `SCREEN_HEIGHT` to match your display resolution
3. Uncomment `RPi.GPIO` in `requirements.txt` and run `pip install -r requirements.txt`
4. Map GPIO pins in `config.py` to match your wiring:

```python
GPIO_FEAR_ADD      = 17   # D-pad Up
GPIO_FEAR_SUBTRACT = 27   # D-pad Down
GPIO_HOPE_ADD      = 22   # D-pad Right
GPIO_HOPE_SUBTRACT = 23   # D-pad Left
GPIO_RESET         = 24   # A button
GPIO_QUIT          = 25   # B button
```

Everything except this section can be developed and tested on a laptop. Hardware is only needed for these deployment steps.
