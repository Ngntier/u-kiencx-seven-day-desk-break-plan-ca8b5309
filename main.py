#!/usr/bin/env python3
"""Seven-Day Desk-Break Plan — writes the plan to entry.txt.

One gentle 5-minute routine per day, no equipment, all moves done
seated or standing at the desk. Move slowly, never force a stretch,
and stop any move that hurts.
"""

import os

PLAN = """Seven-Day Desk-Break Plan — one 5-minute routine a day, no equipment. Move gently; stop any move that hurts.

Mon 10:00 — Neck & shoulders: slow neck rolls, 5 each way; shoulder rolls, 10 backwards; chin tucks, hold 5 sec x5.
Tue 11:00 — Eyes & breath: gaze out a window or across the room 20 sec x3; slow blinks x10; breathe in 4 sec, out 6 sec x5.
Wed 14:00 — Posture reset: sit tall, squeeze shoulder blades 5 sec x8; seated twist, hold 15 sec each side; stand, reach arms up 10 sec.
Thu 10:30 — Hands & wrists: wrist circles, 10 each way; spread fingers wide, hold 5 sec x5; shake hands loose for 20 sec.
Fri 15:00 — Back & hips: standing side bends, hold 10 sec each side; seated forward fold, hold 20 sec; march in place 1 min.
Sat 09:30 — Full reset: neck rolls 5 each way, shoulder rolls 10 back, wrist circles 10 each way, then breathe in 4 sec, out 6 sec x5.
Sun 16:00 — Eyes & posture: 20-20-20 eye rest for 2 min; chin tucks x5; shoulder-blade squeezes x8; slow breaths x5.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
