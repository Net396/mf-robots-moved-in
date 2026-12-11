"""The robots moved in: one-line joke."""

import os

JOKE = (
    "The robots never stormed the house: the kettle started suggesting "
    "I hydrate, the vacuum silently judges my crumbs, and now I ask "
    "the thermostat for permission to be cold."
)


def main() -> None:
    # Quiet takeover, within the 240-character gate.
    assert 1 <= len(JOKE) <= 240, len(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
