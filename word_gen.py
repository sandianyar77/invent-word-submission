WORDS = [
    "tabnesia (n.): the sudden memory wipe that hits the exact second you open a new browser tab.",
    "scrollfog (n.): the mild mental haze from reading twenty headlines without remembering a single one.",
]

def invent_word(index=0):
    line = WORDS[index % len(WORDS)].strip()
    return " ".join(line.split())

if __name__ == "__main__":
    print(invent_word(1))
