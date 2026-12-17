from pathlib import Path

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(
    "I was busy supporting their head and sabotaging their career.\n",
    encoding="utf-8",
)





