#!/usr/bin/env python3
"""One line to my past self, right before that trade.

The warning names the coin, the price, the moment and
the cost, so it could actually have stopped the trade.
"""

import os

COIN = "Dogecoin"
PRICE_IN = 72
PRICE_OUT = 41
STAKE = 4200
LINE = (
    f"Hey, past me — don't buy ${STAKE} of {COIN} at {PRICE_IN} cents "
    "at 2 a.m. on Saturday, because by Monday it is "
    f"{PRICE_OUT} cents and you are explaining the missing rent "
    "to your landlord."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    main()
