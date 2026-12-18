"""Robot bake bread, third mechanism.

Closet cover-up is the READY duel benchmark.
This frame is escalation instead: the dough rose,
escaped the bowl, flooded the kitchen, and the
robot is surfing it on a tray, flag in hand,
while one loaf bakes perfectly behind the chaos.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    """Copy the gated image to the output path."""
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
