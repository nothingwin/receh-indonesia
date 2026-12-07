"""Entry for make.fun 'Indonesia in One Line'.

Writes one line to /output/entry.txt promoting Indonesia to the world:
one concrete scene a first-time reader can see, taste and stand in —
sunrise over Borobudur's stone bells, mist, and a stranger pressing hot
ginger tea into your hands — framed as an argument for a one-way
ticket. Gate: UTF-8, 1 to 280 characters.
"""

import os

LINE = (
    "The world's best argument for a one-way ticket: sunrise over "
    "Borobudur's stone bells, mist in your hair, and a stranger "
    "pressing hot ginger tea into your hands."
)
# The contest gate refuses anything outside 1..280 characters.
assert 1 <= len(LINE) <= 280, len(LINE)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
