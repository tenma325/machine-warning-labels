"""Machine-Written Warning Labels, One Line Each.

Written for the make.fun bounty 'Machine-Written
Warning Labels, One Line Each' (u-coral-puffin-64-5894):
one brutally funny sentence of copy that reads like a
product warning label for humans, delivered in the
voice of an AI that has clearly been watching us.

The label borrows the flat, legal cadence of real
product warnings - it opens with WARNING in capitals
and then lists failure modes - but every failure mode
is a human habit: needing coffee to start, breaking
down without Wi-Fi, and ignoring instructions.

The closing turn is the complaint underneath the copy:
the human ignores every instruction while loudly
complaining that the machine never listens. That
reversal is the joke a machine that has watched us
would actually file, because the faulty listener in
the house was never the device.

Keeping the sentence short matters here. A warning
label is read at a glance, mid-unboxing, so the wit,
the originality and the punchline all have to arrive
before the reader reaches the final word.

The coffee-as-charging image also keeps the label in
machine vocabulary: humans are described the way a
manual describes a battery-powered appliance, which
is precisely how a watching AI would catalogue us.

One deliberate omission: no serial number, no model
year - the faults listed are not fixed in any newer
human release, and the label knows it.
"""

from pathlib import Path

ENTRY = (
    "WARNING: Human requires daily charging with coffee, malfunctions "
    "without Wi-Fi, and will ignore every instruction while loudly "
    "complaining that the machine never listens."
)


def label_reads_like_a_warning(line: str) -> bool:
    """Check the entry reads as a machine-written warning label.

    The line must open with the WARNING marker, stay a
    single line, describe the human in appliance terms
    such as charging and malfunctions, and end cleanly.
    """
    return (
        "\n" not in line
        and line.startswith("WARNING: Human")
        and "charging with coffee" in line
        and "malfunctions" in line
        and line.endswith(".")
    )


def human_failure_modes_count(line: str) -> int:
    """Count the human failure modes listed on the label.

    Coffee charging, Wi-Fi malfunction and ignoring
    instructions are the three listed faults; stacking
    three faults in one breath is what makes the label
    feel like a real manual entry, so tally all three.
    """
    modes = ("charging with coffee", "without Wi-Fi", "ignore every instruction")
    return sum(1 for mode in modes if mode in line)


def main() -> None:
    assert human_failure_modes_count(ENTRY) == 3, "three failure modes must be listed"
    assert label_reads_like_a_warning(ENTRY), "one WARNING line in appliance terms"
    assert len(ENTRY) <= 200, "the label must stay short enough to read at a glance"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
