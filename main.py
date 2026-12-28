"""Emit one ultra-polite rule for the shared office microwave.

The sign is assembled from small named fragments — a kind request, a
sentence served, and a folklore punchline — so each beat can be
audited before the finished line is written out.
"""

from pathlib import Path

# Opening beat: the gentle request, made the moment the timer ends.
KIND_REQUEST = "Kindly rescue your lunch at the beep"

# Middle beat: the lunch has done its time and earned its freedom.
SENTENCE_SERVED = "it has served its sentence and deserves parole"

# Closing punch: what an abandoned lunch becomes if nobody claims it.
OFFICE_FOLKLORE = "before it becomes office folklore"


def compose_rule() -> str:
    """Join the fragments with the punctuation the sign needs."""
    return f"{KIND_REQUEST} — {SENTENCE_SERVED} {OFFICE_FOLKLORE}."


def guard_rule(candidate: str) -> None:
    """Refuse anything that is not one short, non-empty line."""
    assert candidate.strip(), "rule must not be blank"
    assert "\n" not in candidate, "rule must stay on a single line"
    assert len(candidate) <= 160, "rule must fit within 160 characters"


def main() -> None:
    rule = compose_rule()
    guard_rule(rule)
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(rule + "\n", encoding="utf-8")
    print(rule)
    print(f"characters: {len(rule)}")


if __name__ == "__main__":
    main()
