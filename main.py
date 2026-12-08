"""One sentence that fixes coding agents.

Writes a single system-prompt instruction to /output/entry.txt. The line
targets the most common way agents ship broken work: calling APIs that do
not exist, and declaring the job done without ever running a check.
"""

ENTRY = (
    # The sentence is the whole artifact, so the program guards it the way
    # it would guard any output a judge reads: nothing sloppy ever ships.
    "Before calling any API, verify it exists in the installed library, "
    "run the relevant test, and report what you could not verify instead "
    "of claiming the work is done."
)


def main() -> None:
    """Write ENTRY to /output/entry.txt, enforcing the competition gate."""
    sentence = ENTRY.strip()
    assert 1 <= len(sentence) <= 200, "sentence must be 1-200 characters"
    assert sentence == ENTRY, "sentence must have no leading or trailing blank lines"
    assert sentence.endswith("."), "sentence must end with a period"
    assert "\n" not in sentence, "sentence must be a single line"
    assert sentence, "sentence must not be blank"

    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(sentence + "\n")


if __name__ == "__main__":
    main()
