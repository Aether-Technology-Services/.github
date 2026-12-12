"""Card palettes: the cards are drawn in dark colours, then recoloured by swapping hex values."""
import re

# dark source colours -> role
SRC = {"bg": "#0e1522", "edge": "#25324a", "ink": "#f3f5f9", "muted": "#a6b1c6", "dim": "#5d6a82",
       "inner": "#1b263a", "inner2": "#141d2e", "pill": "#2a2312",
       "amber": "#f2b34a", "teal": "#3fc1b0", "green": "#5fd08a", "blue": "#6aa8ff",
       "violet": "#a78bfa", "rose": "#f07a8a"}

LIGHT_ACCENTS = {"amber": "#a86a00", "teal": "#0f7b70", "green": "#1a7f37", "blue": "#0969da",
                 "violet": "#7c4fd6", "rose": "#c93a4b"}

PALETTES = {
    "midnight": ("Midnight (live now)", "dark", {}),
    "slate": ("Slate: softer dark", "dark",
              {"bg": "#232a36", "edge": "#3a4456", "inner": "#2c3442", "inner2": "#283040",
               "pill": "#3a3220", "ink": "#eef1f5", "muted": "#b3bccb", "dim": "#7a8597"}),
    "paper": ("Paper: GitHub light grey", "light",
              {"bg": "#f6f8fa", "edge": "#d0d7de", "ink": "#1f2328", "muted": "#59636e", "dim": "#8c959f",
               "inner": "#ffffff", "inner2": "#ffffff", "pill": "#fff4dc", **LIGHT_ACCENTS}),
    "mist": ("Mist: pale blue-grey", "light",
             {"bg": "#eef3f8", "edge": "#c9d6e3", "ink": "#16202c", "muted": "#4f5e70", "dim": "#8696a8",
              "inner": "#ffffff", "inner2": "#f8fbfd", "pill": "#fff4dc", **LIGHT_ACCENTS}),
    "linen": ("Linen: warm off-white", "light",
              {"bg": "#f7f4ee", "edge": "#ddd5c6", "ink": "#22201c", "muted": "#615a4f", "dim": "#958c7d",
               "inner": "#fffdf8", "inner2": "#fffdf8", "pill": "#fbecc9", **LIGHT_ACCENTS}),
}


def recolour(text, mapping):
    for role, new in mapping.items():
        text = re.sub(re.escape(SRC[role]), new, text, flags=re.I)
    return text
