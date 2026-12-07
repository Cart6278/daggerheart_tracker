# ── Display ──────────────────────────────────────────────────────────────────
SCREEN_WIDTH = 800  # Change to match final display (e.g. 800)
SCREEN_HEIGHT = 480  # Change to match final display (e.g. 480)
FPS = 30  # Frames per second — 30 is smooth, 60 unnecessary
FULLSCREEN = False  # Set True on Pi; False during laptop development
RESIZABLE = True  # Allow window resizing during laptop development; set False on Pi


# ── Sprite scaling ────────────────────────────────────────────────────────────
GEM_NATIVE_SIZE = 32  # Native pixel art size (32x32 per frame)
GEM_SCALE = 3  # Scale multiplier — nearest-neighbor (keeps pixel look)
GEM_DISPLAY_SIZE = GEM_NATIVE_SIZE * GEM_SCALE  # = 96px rendered size
GEM_COLS_MAX = 6  # Starting columns; wraps in steps of 2 as window shrinks

# ── Game rules ────────────────────────────────────────────────────────────────
FEAR_MIN = 0
FEAR_MAX = 12  # Daggerheart standard maximum
HOPE_MIN = 0
HOPE_MAX = 6  # Daggerheart standard maximum

# ── Animation ─────────────────────────────────────────────────────────────────
ANIM_APPEAR_FRAMES = 8  # Number of frames in the 'gem appears' animation
ANIM_VANISH_FRAMES = 8  # Number of frames in the 'gem vanishes' animation
ANIM_FRAME_DURATION = 60  # Milliseconds per frame (60ms = ~16fps for animation)

# ── Display mode ──────────────────────────────────────────────────────────────
GRAYSCALE_MODE = False  # Set True for e-ink / liquid-ink displays
HIDE_HOPE = False  # Set True to display only Fear tracker
SHOW_STARTUP_MENU = True  # Show menu on launch to configure display modes

# ── Colors (RGB tuples) ───────────────────────────────────────────────────────
_COLOR_BG_COLOR = (18, 10, 30)
_COLOR_FEAR_TEXT_COLOR = (174, 232, 4)
_COLOR_HOPE_TEXT_COLOR = (50, 150, 200)
_COLOR_UI_MUTED_COLOR = (122, 107, 138)

_COLOR_BG_GRAY = (00, 00, 00)  # Black
_COLOR_FEAR_TEXT_GRAY = (125, 125, 125)  # Dark gray
_COLOR_HOPE_TEXT_GRAY = (225, 225, 225)  # White — hope counter
_COLOR_UI_MUTED_GRAY = (170, 170, 170)  # Light gray hint text

# Active colors — set from the palettes above by apply_color_mode().
# This file is the single source of truth for colors: change the palette
# values above, never these directly.
COLOR_BG = _COLOR_BG_COLOR
COLOR_FEAR_TEXT = _COLOR_FEAR_TEXT_COLOR
COLOR_HOPE_TEXT = _COLOR_HOPE_TEXT_COLOR
COLOR_UI_MUTED = _COLOR_UI_MUTED_COLOR


def apply_color_mode():
    """Set the active COLOR_* values from GRAYSCALE_MODE.

    Called once below at import, and again by main.py after the startup
    menu changes GRAYSCALE_MODE.
    """
    global COLOR_BG, COLOR_FEAR_TEXT, COLOR_HOPE_TEXT, COLOR_UI_MUTED
    if GRAYSCALE_MODE:
        COLOR_BG = _COLOR_BG_GRAY
        COLOR_FEAR_TEXT = _COLOR_FEAR_TEXT_GRAY
        COLOR_HOPE_TEXT = _COLOR_HOPE_TEXT_GRAY
        COLOR_UI_MUTED = _COLOR_UI_MUTED_GRAY
    else:
        COLOR_BG = _COLOR_BG_COLOR
        COLOR_FEAR_TEXT = _COLOR_FEAR_TEXT_COLOR
        COLOR_HOPE_TEXT = _COLOR_HOPE_TEXT_COLOR
        COLOR_UI_MUTED = _COLOR_UI_MUTED_COLOR


apply_color_mode()

# ── Input: Keyboard (development / laptop) ────────────────────────────────────
KEY_FEAR_ADD = "up"
KEY_FEAR_SUBTRACT = "down"
KEY_HOPE_ADD = "right"
KEY_HOPE_SUBTRACT = "left"
KEY_RESET = "r"
KEY_QUIT = "q"

# ── Input: GPIO (Raspberry Pi hardware) ───────────────────────────────────────
# Set USE_GPIO = True when running on Pi hardware
USE_GPIO = False
GPIO_FEAR_ADD = 17  # D-pad Up
GPIO_FEAR_SUBTRACT = 27  # D-pad Down
GPIO_HOPE_ADD = 22  # D-pad Right
GPIO_HOPE_SUBTRACT = 23  # D-pad Left
GPIO_RESET = 24  # A button
GPIO_QUIT = 25  # B button (long-press to quit)
