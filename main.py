"""Cashmere Cafe: a simmered vanilla-coffee room scent.

The trick is restraint. Toasted oats and cocoa nibs give the coffee a
soft, biscuity cushion, cardamom lifts the vanilla so it reads plush
rather than sweet, and a whisper of salt keeps the whole pan from
turning cloying. Everything comes from an ordinary kitchen cupboard.
"""

import os
import sys
from pathlib import Path


def compose_recipe() -> str:
    """Assemble the entry text, one deliberate line at a time."""
    lines = [
        "Cashmere Café — vanilla-coffee room scent",
        "Need: 500 ml water; 2 tbsp coarse dark-roast coffee; 1 tbsp rolled oats; ½ vanilla pod, split and scraped (pod kept); 2 crushed green cardamom pods; 1 tsp cocoa nibs; 1 orange-peel strip, pith trimmed; ⅛ tsp sea salt.",
        "1. Toast oats and nibs dry over medium-low heat, 2 minutes, until biscuity.",
        "2. Add all to a pan, bring to steaming, then simmer uncovered on the lowest heat 20 minutes. Never boil: it makes coffee harsh and buries the vanilla.",
        "3. Top up with 100 ml water every 30 minutes; refresh after 2 hours.",
        "Scent: plush vanilla first, dark coffee cushioned by toasted oat and cocoa, cardamom's cool green lift, orange glowing beneath — the last table in a velvet café, salt keeping sweetness poised. Rooms only; never on skin, never drink.",
    ]
    return "\n".join(lines) + "\n"


def output_target() -> Path:
    """argv[1] wins, then OUTPUT_PATH, then the grader's default."""
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return Path(from_env)
    return Path("/output/entry.txt")


def main() -> None:
    target = output_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(compose_recipe(), encoding="utf-8")


if __name__ == "__main__":
    main()
