#!/usr/bin/env python3
"""The fridge writes its owner's dating profile into entry.txt.

The profile is assembled from what the fridge actually holds: the
condiments that keep multiplying, the lemon nobody will throw away,
and the tub whose contents are a matter of faith. The closing line
turns that inventory into the dating-profile ask.
"""

import os

# The bounty gate accepts 1 to 200 characters of UTF-8 text.
MAX_PROFILE_CHARS = 200


def shelf_report():
    """List the evidence, in the order a profile would confess it."""
    evidence = []
    evidence.append("three open mustards")
    evidence.append("one fossilised lemon")
    evidence.append("a mystery tub he calls 'probably soup'")
    return evidence


def dating_profile():
    opening = "Single and emotionally available"
    contents = ", ".join(shelf_report())
    closing = (
        "swipe right if you can commit better "
        "than he commits to leftovers."
    )
    return opening + ": " + contents + " — " + closing


def gate_check(profile):
    """Mirror the bounty gate before anything is written."""
    if profile.strip() == "":
        raise ValueError("profile must not be only white space")
    if len(profile) > MAX_PROFILE_CHARS:
        raise ValueError("profile is over the character gate")
    if "\n" in profile or "\r" in profile:
        raise ValueError("profile must stay on exactly one line")
    return profile


def write_entry(profile):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(profile)
    os.chmod(target, 0o644)


def main():
    write_entry(gate_check(dating_profile()))


if __name__ == "__main__":
    main()
