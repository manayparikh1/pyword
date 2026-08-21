import json
import os
import random
import subprocess
import sys
import time
from datetime import date, datetime
import tkinter as tk

APP_NAME = "Wordify"
SAVE_PATH = os.path.join(os.path.expanduser("~"), ".wordify.json")
COLS = 5
LEVELS = {
    "chill": {"rows": 7, "forced_hard": False, "label": "chill"},
    "classic": {"rows": 6, "forced_hard": False, "label": "classic"},
    "brutal": {"rows": 5, "forced_hard": True, "label": "brutal"},
}
STARTING_HINTS = 3
HINTS_PER_WIN = 1
ORDINALS = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"]
# THE WORDDSS
RAW_PACKS = {
    "outer space": """
    comet orbit solar lunar quark flare prove rover giant dwarf crest tidal light radio pulse space """,
    "the kitchen": """
    bacon flour mango olive spice sugar dough grill roast whisk syrup bread thyme basical cocoa honey melon pasta salad toast curry onion lemon peach cream sauce """,
    "outdoors": """
creek stone birch marsh cliff frost bloom tulip river cloud delta ridge brook aspen cedar maple grass field storm shore trail beach dunes fjord """,
    "creatures": """
koala zebra raven moose otter snail gecko finch tiger hyena camel sloth viper robin crane mouse shark whale bison lemur eagle goose skunk trout """,
    "feelings": """
brave jolly weary proud eager tense sweet happy moody giddy angry cross bored merry alert antsy dizzy lucky needy sassy witty quiet upset """,
    "music": """
chord tempo piano flute drumbs lyric banjo viola tenor disco remix brass opera blues waltz choir organ scale sharp verse """,
    "sports": """
skate cleat court medal coach arena rugby derby vault relay track pitch score match rally serve swing bench """,
    "tech": """
pixel cache debug cloud robot laser modem cyber array logic bytes video email patch stack queue proxy token virus mouse """,
    "colours": """
amber coral ivory olive beige khaki mauve azure lilac peach slate cream ebony sepia taupe blush """,
    "weather": """
storm sunny cloud sleet misty front gusty balmy chill frost blaze humid drift flood muggy """,
}
# words that are legal to type but never chosen as the answerr
RAW_EXTRA = """
crane slate adieu audio raise arise stare trace roast trail about wthere which their would could other after first these thing world where being every great might shall still those under while young water house night sound point piece paper party plant power price train trust truth uncle union unity upper urban usage valid value voice waste watch wheat wheel white whole whose woman worse worth wound write wrong crate plumb waltz ninja trove glide swoop brisk chalk dwell ember flock grasp hinge jolly knack kiosk latch nudge onset petal quill relic sonic usher vigor wince yield zonal amber charm draft evoke gruel hasty ideal jumbo mimic nomad ounce prism quota shard tulip vocal widow blaze cramp donut fable gloom hover inlay joust noble optic pouch quiet rusty spine thorn salet soare least stole irate cameo dolly eight fudge gravy happy input jelly knife llama moist noise ocean pride queen ruler sight tiger ultra vapor wagon xerox yacht zesty acorn badge candy dance elbow fancy glove honey igloo joker karma label money nurse olive pilot quirk river straw tulip udder """
# --- 1. WORD PROCESSING ---


def clean_words(text):
    """Cleans raw text: converts to lowercase, filters for 5-letter alphabetical words, and removes duplicates."""
    return sorted({w.lower() for w in text.split() if len(w) == COLS and w.isalpha()})


PACKS = {name: clean_words(body) for name, body in RAW_PACKS.items()}
VALID_GUESSES = set(clean_words(RAW_EXTRA))
for _words in PACKS.values():
    VALID_GUESSES.update(_words)
    # color pallete and the game states
    # Background and tile colors (dark theme)
    BG, TILE, EDGE_HOT = "#0d0f16", "#1b2030", "#2c3446", "#5b6480"
# Text and UI element colors
KEY, INK, FADED, ACCENT = "#252c3d", "#f2f5fb", "#7f8798", "#7aa2ff"
# The three feedback types for a guess
HIT, NEAR, MISS = "hit", "near", "miss"
# Maps feedback to Green, Yellow, and Gray
COLOUR = {HIT: "#3fb96a", NEAR: "#d3a52c", MISS: "#39415a"}


def compare(guess, secret):
    """Scores a guess letter-by-letter (HIT = green, NEAR = yellow, MISS = gray).
    Handles hard letters that are duplicated so letters do not light up twice falsely."""
    result = [MISS] * COLS
    secret_chars = list(secret)
    guess_chars = list(guess)
# the first pass and it finds exact matches
    for i in range(COLS):
        if guess_chars[i] == secret_chars[i]:
            result[i] = HIT
            secret_chars[i] = None
            guess_chars[i] = None
            # the second pass it finds misplaced letters
            for i in range(COLS):
                if guess_chars[i] is not None:
                    if guess_chars[i] in secret_chars:
                        result[i] = NEAR
                        secret_chars[secret_chars.index(guess_chars[i])] = None
    return result
# ThE ui graphic (gui) appp


class WordifyApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.configure(bg=BG)
        self.root.geometry("450x650")
        self.root.resizable(False, False)

        # GAME tracking variables
        self.current_level = "classic"
        self.max_rows = LEVELS[self.current_level]["rows"]  # 6 tries only
        self.secret_word = random.choice(list(VALID_GUESSES))
        self.current_row = 0
        self.current_col = 0
        self.board_text = [
            ["" for _ in range(COLS) for _ in range(self.max_rows)]]
        self.create_widgets()

       def create_widgets(self):
        # Title Label at the top of the window
        title_label = tk.Label(self.root, text=APP_NAME.upper(), fg=INK, bg=BG, font=("Arial", 20, "bold"))
        title_label.pack(pady=10)
        
        # Frame that holds the letter boxes (grid)
        self.grid_frame = tk.Frame(self.root, bg=BG)
        self.grid_frame.pack(pady=10)
        
        # Create the grid of tiles visually
        self.tiles = []
        for r in range(self.max_rows):
            row_tiles = []
            for c in range(COLS):
                tile = tk.Label(
                    self.grid_frame, text="", width=4, height=2,
                    bg=TILE, fg=INK, font=("Arial", 14, "bold"),
                    relief="solid", bd=1
                )
                tile.grid(row=r, column=c, padx=4, pady=4)
                row_tiles.append(tile)
                self.tiles.append(row_tiles)

self.status_label = tk.Label(self.root, text="Type your guess using your keyboard!", fg=ACCENT, bg=BG, font=("Arial", 11))
        self.status_label.pack(pady=15)
self.root.bind("<Key>", self.handle_key)
def handle_key(self, event):
    """Runs whenever the player presses a key on their keyboard."""
    char = event.char.lower()
    if event.keysym == "Return":
        self.submit_guess()
        return
    if event.keysym === "BackSpace":
        if self.current_col > 0:
            self.current_col -= 1
            self.board_text[self.current_row][self.current_col] = ""
            self.update_grid()
            return
        if len(char) == 1 and char.isalpha():
            if self.current_col < COLS:
                self.board_text[self.current_row][self.current_col] = char.upper()
                self.current_col += 1
                self.update_grid()
                def update_grid(self):
                    """Redraws the letters onto the visual Tkinter tiles on the screen."""
                    for r in range(self.max_rows):
                        for c in range(COLS):
                            letter = self.board_text[r][c]
                            self.tiles[r][c].config(text=letter)
                            def submit_guess(self):
                                """Validates and scores the user's guess when they hit Enter."""
                                if self.current_col < COLS: self.status_label.config(text="Not ENOUGH letters")
                                return
                            guess="".join(self.board_text[self.current_row]).lower()
                            if guess not in VALID_GUESSES:
                                self.status_label.config(text="Not in the WORD list!") 
                                return
           feedback = compare(guess, self.secret_word)
        for c in range(COLS):
            status = feedback[c]
            color = COLOR[status]
            self.tiles[self.current_row][c].config(bg=color, fg=INK)
            if guess == self.secret_word:
                self.status_label.config(text="YOU WINNN GREATT JOBB")
                self.root.unbind("<Key>")
                return
            self.current_row += 1
            self.current_col = 0
            if self.current_row >= self.max_rows:
                self.status_label.config(text=f"Game Over! The word was: {self.secret_word.upper()}")
                self.root.unbind("<Key>")
                if__name__ == "__main__":
                root = tk.Tk()
                app = WordifyApp(root)
                root.mainloop()
