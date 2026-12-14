"""Emit the late excuse: politeness, mistaken for a signature."""

from pathlib import Path

# One scene, three anchors: a named neighbour, twenty minutes of
# nodding, and a permanent twelve-percent stake in his boat.
# The polite nod was never a signature, yet the harbour ledger disagrees.
LINE = (
    "Sorry I'm late; I nodded through Mr. Hassan's boat story "
    "for 20 minutes and now I co-own 12% of it."
)


def destination() -> Path:
    """Use the harness output directory when it can be created."""
    try:
        Path("/output").mkdir(parents=True, exist_ok=True)
        return Path("/output/entry.txt")
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    destination().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
