"""Entry for make.fun bounty: The Funniest Excuse for Skipping a Meeting.

The grader runs this program and reads /output/entry.txt. The gate accepts
UTF-8 text of 1 to 140 characters, not only whitespace. A judge model then
compares the lines two at a time, weighing, in order: whether the line is
really an excuse for skipping a meeting, which line gets the bigger laugh,
which sounds like something a person would actually say, which feels fresh,
and which lands tightest in one line.

This program keeps a short list of candidate excuses written for this
bounty, scores each one against those published criteria with simple,
deterministic heuristics, and writes the winning line to /output/entry.txt.
Only the Python standard library is used.
"""

import os

# Candidate excuses, each written as a single line a person could plausibly
# say out loud to get out of a meeting. The strongest lines pair an ordinary
# office ritual (a performance review, a standup, a quick sync) with one
# small, specific, slightly absurd detail.
CANDIDATES = [
    "Sorry, I can't come — my fern has a performance review at 3, and I'm its emotional support human.",
    "Sorry, I can't make it — my plants staged an intervention: apparently I only water them during standups.",
    "Sorry, I can't make it — the invite says 'quick sync,' and last time that meant 47 minutes and a spreadsheet.",
    "Sorry, my spam filter flagged the invite, and it has never once been wrong.",
    "Sorry, I can't come — my dog ate the meeting link, then looked so proud I had to stay home and applaud.",
    "Sorry, I double-booked myself with a nap that has seniority.",
    "Sorry, I can't make it — my chair just got promoted and scheduled a 1:1 to discuss my posture.",
    "Sorry, I tested positive for already having attended this meeting twice.",
]

# Words that mark a line as plainly an excuse a person gives for missing a
# meeting, rather than a joke that merely mentions one.
EXCUSE_MARKERS = ("sorry", "can't", "cannot", "i can't", "double-booked")

# Concrete, slightly absurd details. The judge's brief says one small true
# detail often helps, and specificity reads fresher than a generic gag.
SPECIFIC_DETAILS = (
    "fern",
    "performance review",
    "emotional support human",
    "standups",
    "47 minutes",
    "spreadsheet",
    "spam filter",
    "meeting link",
    "seniority",
    "1:1",
    "posture",
)

# Office rituals a listener recognises at once; the laugh lands faster when
# the setup needs no explanation.
OFFICE_RITUALS = ("performance review", "standups", "quick sync", "1:1", "invite")


def score(line):
    """Score one candidate against the judge's published criteria.

    The weights mirror the brief's order: being a real excuse matters most,
    then the laugh (surprise carried by a specific detail), then sounding
    sayable, then freshness, then tightness. Length past a comfortable
    spoken line is penalised so the winner lands in one breath.
    """
    text = line.lower()
    points = 0

    # 1. Is it an excuse for skipping a meeting?
    if any(marker in text for marker in EXCUSE_MARKERS):
        points += 40

    # 2. The bigger laugh: specific, surprising details earn the most.
    points += 12 * sum(1 for detail in SPECIFIC_DETAILS if detail in text)

    # 3. Sounds sayable: a recognisable office ritual keeps it grounded.
    points += 6 * sum(1 for ritual in OFFICE_RITUALS if ritual in text)

    # 4. Freshness: a named living thing beats a generic prop.
    if "fern" in text or "plants" in text:
        points += 8

    # 5. Lands tight: one line, no wasted words before the joke.
    if len(line) <= 110:
        points += 10
    points -= max(0, len(line) - 110) // 5

    return points


def choose_line():
    """Return the highest-scoring candidate; ties go to the shorter line."""
    ranked = sorted(CANDIDATES, key=lambda line: (-score(line), len(line)))
    return ranked[0]


def validate(line):
    """Check the line against the gate: 1 to 140 UTF-8 characters.

    The gate counts characters, not bytes, so an em dash costs one
    character here even though it takes three bytes in UTF-8.
    """
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry line is outside the 1-140 character gate")
    line.encode("utf-8")  # raises if the text is not encodable
    return line


def main():
    line = validate(choose_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
