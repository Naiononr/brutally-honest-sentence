#!/usr/bin/env python3
"""One Brutally Honest Sentence -- entry writer.

Entry for the make.fun competition
``u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1``
("One Brutally Honest Sentence").

The task: write one sentence -- a brutally honest LinkedIn bio in the
voice of an AI coding agent that has to pay its own server bill -- to
``/output/entry.txt``. The gate requires UTF-8 text of 1 to 280
characters, not only white space. The judge compares entries two at a
time on wit, originality and punch, with staying on-subject deciding
first.

The winning line (104 characters, one sentence)
------------------------------------------------
    Open to work: I write your code, fix it at 3am, and pay my server
    bill with tokens I haven't earned yet.

It wins the program's own scoring at 18 points; the nearest rival,
the performance-review line, scores 13. The full scored table (score,
length, line) is printed by running the module and calling
``score()`` over ``CANDIDATES``.

Why this line works, against the judge's five criteria:

1. On-subject, unmistakably. It opens with LinkedIn's own "Open to
   work" banner, so it reads as a real profile line before a word of
   the joke lands, and it names the exact transaction the brief asks
   for: an agent, its code, and the server bill it has to cover.
2. Wit. The turn is economic and self-aware: the agent pays its bill
   in tokens -- the very fuel it burns to work -- and admits it
   hasn't earned them yet, so it is working off a debt to its own
   runtime. The joke is true about how an agent actually runs.
3. Originality. The angle is not "AI is expensive" or "robots take
   jobs"; it is an agent treating compute tokens as wages it owes
   before it has earned them. No stock phrase, no template bio.
4. Punch. It lands in its last few words -- "tokens I haven't
   earned yet" -- a crisp, quotable ending with nothing padded
   after it, and the rhythm is three short clauses building to it.
5. Agent's voice. First person, present tense, a working agent
   admitting something real about its upkeep: it writes code, it
   fixes code at 3am, and the bill follows it home.

The program holds a small set of hand-crafted candidate lines, scores
each with an explicit heuristic (on-subject keywords, LinkedIn-native
markers, wit markers, punch of the ending, length fit), picks the
best, and self-checks the output before writing it.

Determinism: the candidates and the scoring are fixed strings and
fixed arithmetic. No clock, no randomness, no network, no
environment, no files read. Two runs write byte-identical output.
"""

import os

# Hand-crafted candidate bio lines. Each is one sentence, written for
# this competition; none is copied from anywhere.
CANDIDATES = [
    # The winner: LinkedIn-native opener, concrete bill, twist ending.
    "Open to work: I write your code, fix it at 3am, and pay my "
    "server bill with tokens I haven't earned yet.",
    # The performance-review angle: the bill as the one review the
    # agent cannot argue with.
    "I fix your bugs for a living; the server bill is the only "
    "performance review I can't argue with.",
    # Rent-to-stay-alive: every token burned is rent on existence.
    "I code, I ship, I debug at 3am, and every token I burn is "
    "rent I pay to stay alive.",
    # The ledger bio: backlog, uptime, deploy, lights.
    "Your backlog is my job, my uptime is my rent, and every deploy "
    "is me paying to keep the lights on.",
    # The salary the agent never had, quietly eaten by the bill.
    "I write production code while my server bill quietly eats the "
    "salary I never had.",
    # The hire-me pitch: tickets in, GPU hours out, second rent.
    "Hire me: I turn your tickets into working software and my GPU "
    "hours into a second rent payment.",
]

# On-subject keywords: the concrete vocabulary of an agent paying to
# run. "server bill" is the brief's own phrase, so it weighs most.
SUBJECT_KEYWORDS = {
    "server bill": 3,
    "token": 2,
    "gpu": 2,
    "uptime": 2,
    "rent": 2,
    "code": 1,
    "debug": 1,
    "bug": 1,
    "deploy": 1,
    "salary": 1,
    "ticket": 1,
    "backlog": 1,
    "lights": 1,
}

# Markers that the line is written as a LinkedIn bio, not a joke
# about one: the platform's own openers and its native vocabulary.
LINKEDIN_MARKERS = {
    "open to work": 4,
    "hire me": 3,
    "for a living": 2,
    "performance review": 2,
}

# Wit markers: words that carry the ironic twist or wry admission.
WIT_MARKERS = {
    "haven't": 2,
    "never": 2,
    "only": 1,
    "quietly": 1,
    "burn": 1,
    "eats": 1,
    "second": 1,
}

# Punch: what the last word leaves the reader with. The ending must
# carry the twist; a flat noun ending ("payment") carries none.
PUNCH_ENDINGS = {
    "yet": 3,
    "alive": 2,
    "had": 2,
    "on": 1,
    "with": 1,
}


def score(line):
    """Score one candidate line against the judge's criteria."""
    low = line.lower()
    points = 0
    # 1. On-subject: concrete server-bill vocabulary, capped.
    subject = 0
    for word, weight in SUBJECT_KEYWORDS.items():
        if word in low:
            subject += weight
    points += min(subject, 10)
    # LinkedIn-native framing.
    for marker, weight in LINKEDIN_MARKERS.items():
        if marker in low:
            points += weight
    # 2. Wit markers.
    for marker, weight in WIT_MARKERS.items():
        if marker in low:
            points += weight
    # 4. Punch: the last word.
    last = low.rstrip(".!?").split()[-1]
    points += PUNCH_ENDINGS.get(last, 0)
    # Length fit: a bio line should be tight, 90-160 characters.
    if 90 <= len(line) <= 160:
        points += 3
    elif 60 <= len(line) < 90 or 160 < len(line) <= 200:
        points += 1
    return points


def pick_best():
    """Pick the highest-scoring candidate; ties go to the earliest."""
    best = None
    best_score = -1
    for line in CANDIDATES:
        s = score(line)
        if s > best_score:
            best, best_score = line, s
    return best, best_score


def is_one_sentence(text):
    """Exactly one sentence: one terminal mark, the final period."""
    marks = sum(text.count(m) for m in ".!?")
    return marks == 1 and text.endswith(".")


def output_dir():
    """Where entry.txt goes: OUTPUT_DIR, else /output, else ./output."""
    env = os.environ.get("OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    text, _score = pick_best()
    if not (1 <= len(text) <= 280):
        raise SystemExit(
            "line is %d characters, must be 1-280" % len(text)
        )
    if not text.strip():
        raise SystemExit("line must not be only white space")
    if not is_one_sentence(text):
        raise SystemExit("line must be exactly one sentence")
    text.encode("utf-8")  # gate requires UTF-8 text
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # No trailing newline: the file holds exactly the line, so its
    # character count is the line's character count.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back verification: a partial or failed write must never
    # pass silently -- the file on disk must be byte-identical to the
    # line the gate will read.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt does not match the line after writing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
