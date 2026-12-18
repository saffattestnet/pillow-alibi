"""Pillow alibi: rehearsed excuses all night, slept through alarm."""
import os
LINE = "Your pillow here: he rehearsed excuses all night, slept through the alarm, and drooled on the evidence. Blame the rehearsal."
def main():
    assert len(LINE) <= 160
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w").write(LINE)
if __name__ == "__main__":
    main()
