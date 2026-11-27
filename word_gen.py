import pathlib

ENTRY_PATH = pathlib.Path("/output/entry.txt")
ENTRY_TEXT = "sonder n. The profound realization that each random passerby's life is as vivid and complex as your own."

def invent_word():
    line = " ".join(ENTRY_TEXT.replace("\r", " ").replace("\n", " ").split())
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(line, encoding="utf-8")
    return line

if __name__ == "__main__":
    print(invent_word())
