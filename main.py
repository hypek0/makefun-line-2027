"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt: the busiest Bitcoin wallet will probably
belong to an AI agent that never slept, never owned anything, and never
once checked the price.
"""

import os

LINE = "In 2027, Bitcoin's busiest wallet will probably belong to an AI agent that never slept, never owned anything, and never once checked the price."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
