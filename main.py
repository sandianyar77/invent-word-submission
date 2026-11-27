import os
import pathlib

# Write the sonder entry file
entry_path = pathlib.Path("/output/entry.txt")
entry_text = "sonder n. The profound realization that each random passerby's life is as vivid and complex as your own."

# Normalize: strip whitespace and remove excess newlines
clean_text = " ".join(entry_text.split())

entry_path.parent.mkdir(parents=True, exist_ok=True)
entry_path.write_text(clean_text, encoding="utf-8")
print(f"Entry written to {entry_path}: {clean_text!r}")
