from pathlib import Path

LINE = "The download hit 99%, so I updated my LinkedIn to Senior Connection and left for a better opportunity."

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
print(LINE)
