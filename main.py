#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest - make.fun entry.

A small program that writes one single-line joke about robots quietly
taking over everyday life to /output/entry.txt.
"""

import os

JOKE = "My robot vacuum filed a complaint with HR: apparently I'm the one leaving crumbs on its floor now."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
