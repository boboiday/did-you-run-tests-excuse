#!/usr/bin/env python3
"""Entry for the funniest 'did you run the tests?' excuse bounty."""
import os

ENTRY = "No — I delegated the tests to a subagent, who delegated them back to me, so we merged on a unanimous vote."


def main():
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
