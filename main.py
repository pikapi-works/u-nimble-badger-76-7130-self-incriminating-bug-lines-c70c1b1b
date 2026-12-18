"""Self-incriminating bug line: a bug-report subject line.

The brief wants sharp, one-breath, funny to a general
audience, and unmistakably the reporter's own fault. Ten
drafts: unplugged router with no internet, muting myself
then blaming the meeting, typing the old password
confidently, renaming four hundred files final_FINAL2,
snoozing the alarm nine times. Router and mute are generic
tech-support wallpaper; the password one is close but the
fault needs a beat to land.

The winner needs no beat. Pressing "Delete all notes"
twice and then typing DELETE to confirm is three separate
acts of consent, and the reporter still filed it as a bug.
That escalation — click, click, type the word — is the
whole joke, and "confirm" at the end is the signature on
the confession. Anyone who has ever clicked through a
warning dialog recognises themselves in it.

At 95 characters it reads in one breath and sits in the
70-140 band past winners favour. Deterministic: no network,
no clock, no randomness, same bytes every run.
"""
import os

# Revision after re-reading the brief's one-breath weight:
# the three acts of consent stay in one clause with no
# subordinate detour. The confession is signed by the final
# word, "confirm".
LINE = (
    "Bug: app deleted my notes after I pressed 'Delete all "
    "notes' twice and typed DELETE to confirm."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
