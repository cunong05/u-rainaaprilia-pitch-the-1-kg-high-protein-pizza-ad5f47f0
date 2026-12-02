#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun program/v1).

Writes one single-line pitch for the 1 kg high-protein pizza to
/output/entry.txt. Deterministic: no input, no network, no randomness,
so every run produces byte-identical output.
"""

import os

PITCH = (
    "One kilo of pizza, 140g of protein, zero compromise. "
    "Knead 250g self-raising flour with 250g Greek yoghurt, roll it thin, "
    "then load it with 120g tomato passata, 150g low-fat mozzarella, 30g parmesan "
    "and 150g sliced chicken breast. "
    "At 220°C it bakes in 15 minutes: a crisp, chewy crust, bubbling golden "
    "cheese, juicy chicken under oregano and chilli flakes. "
    "A quarter carries about 35g of protein — a full post-gym meal that still "
    "tastes like Friday night. "
    "One supermarket shop, one tray, one home oven, no protein powder: "
    "just a proper pizza built like a gym meal. Bake it tonight."
)


def main() -> None:
    text = PITCH.strip()
    assert 1 <= len(text) <= 600, f"pitch is {len(text)} chars, must be 1-600"
    assert text.strip(), "pitch must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
