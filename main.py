#!/usr/bin/env python3
"""One word for today's Wi-Fi, plus a short verdict from an older modem."""

import os

ENTRY = "Dialup. Grandma's modem just called my Wi-Fi slow."


def check_entry(text):
    # Split the headline word from its trailing remark, then keep both
    # the whole line and that remark inside the bounty's size limits.
    headline, _, remark = text.partition(". ")
    assert headline and " " not in headline, "headline must be one word"
    assert len(text) <= 180, "whole entry is over 180 characters"
    assert len(remark.split()) <= 8, "remark runs past eight words"
    assert len(remark) <= 100, "remark is over 100 characters"


def main():
    check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
