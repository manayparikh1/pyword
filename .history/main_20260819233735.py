import json
import os
import random
import subprocess
import sys
import time
from datetime import data, datetime
import tkinter as tk

APP_NAME = "Wordify"
SAVE_PATH = os.path.join(os.path.expanduser("~"), ".wordify.json")
COLS = 5
LEVELS = {
    "chiil": {"rows": 7, "forced_hard": False, "label": "chill"},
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
creek stone birch marsh cliff frost bloom tulip river cloud delta ridge brook aspen cedar maple grass field storm shore trail beach dunes fjord""",
"creatures": """
koala zebra raven moose otter snail gecko finch tiger hyena
}
