"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after waking up two hours
late: under 25 words, believable but ridiculous.
"""

ENTRY = (
    "Boss, sorry \u2014 my cat sat on my phone and snoozed every alarm "
    "with her butt. Two hours late, running in now!"
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
