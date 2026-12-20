"""What the Fridge Grumbles at 2 AM -- make.fun bounty entry.

Writes the single funniest one-line complaint from a refrigerator at
2 AM to /output/entry.txt. Pure Python standard library only.

Method: ten candidate lines are scored against the judge's brief, in
the brief's own order -- (1) a complaint from a refrigerator at 2 AM
in the appliance's own voice, (2) a real punchline that lands in one
pass, (3) the fridge itself: cold, put upon, counting what it keeps,
(4) specific and fresh, not a stock snack/diet/left-open line,
(5) economy of words. Highest total wins; ties break shorter.
"""

import os

# (text, fridge_2am, punchline, fridge_voice, specific, economy) /10.
CANDIDATES = [
    ("2 AM, and Gerald, Tuesday's Tupperware, still hasn't moved out. "
     "He's not food anymore. He's a tenant.", 10, 10, 10, 10, 8),
    ("My light comes on for you at 2 AM. Yours, apparently, does not.",
     9, 9, 8, 7, 10),
    ("Fourteen hot sauces, no milk, one lemon half. I'm not a fridge, "
     "I'm a museum of your optimism.", 8, 9, 9, 10, 8),
    ("You only visit me at 2 AM, barefoot, whispering. I'm not your "
     "fridge anymore. I'm your accomplice.", 10, 9, 9, 8, 8),
    ("I've held that baking soda since 2019. It's not freshening "
     "anything. We're both just pretending now.", 7, 8, 9, 10, 8),
    ("The frozen peas have treated more injuries than meals. I'm a "
     "first-aid kit with a light.", 7, 9, 8, 9, 9),
    ("I hum all night so you can sleep, and you still open me at 2 AM "
     "like I'm hiding a better fridge inside.", 10, 8, 9, 8, 7),
    ("Those eggs expired in March. I've been guarding them like "
     "they're the last of their kind.", 7, 8, 9, 9, 9),
    ("I'm set to 3 degrees and still the warmest relationship in this "
     "kitchen.", 7, 8, 8, 7, 10),
    ("My ice maker drops cubes at 3 AM just to feel something. You "
     "could at least pretend it's me you're here for.", 8, 8, 9, 9, 7),
]

# Why the winner wins, against the brief's order:
# - 2 AM fridge voice: the hour is the first two words, and the grudge
#   is counted in days -- Gerald arrived on Tuesday and never left.
# - Punchline: a two-step turn, "not food anymore" then "He's a
#   tenant", that lands in one pass.
# - Fridge itself: petty, put upon, keeping stock of what it holds;
#   the leftover has been promoted to a resident it cannot evict.
# - Specific: a named Tupperware beats stock lines about snacks,
#   diets or the door left open.
# - Economy: 101 of 139 characters, no slack in the setup.
MAX_CHARS = 139
# The grader may point MAKEFUN_OUTPUT_DIR at its output folder; an
# explicit OUTPUT_PATH (local testing) wins, /output is the default.
OUTPUT_PATH = os.environ.get("OUTPUT_PATH") or os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def score(candidate):
    """Total judge-brief score across the brief's five criteria."""
    return sum(candidate[1:])


def pick(candidates):
    """Highest total wins; ties go to the shorter text."""
    return min(candidates, key=lambda c: (-score(c), len(c[0])))[0]


def validate(text):
    """The gate: UTF-8 text of 1 to 139 characters, not only space."""
    assert text == text.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-139 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one line"


def main():
    text = pick(CANDIDATES)
    validate(text)
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    # Write atomically, then read back: the judge must see exactly
    # the validated line, never a half-written file.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt must hold the chosen line"
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
