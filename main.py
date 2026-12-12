import os

# Noodle reviewer: third packet, 2am pot, untouched assignment nearby.
# Two stars, seasoned avoidance pretending to be a snack.
LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07am and eaten "
    "from the pot over your untouched 9am assignment — I'm not a "
    "snack, I'm the snooze button you season."
)

# Review stays one line, steam and all.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
