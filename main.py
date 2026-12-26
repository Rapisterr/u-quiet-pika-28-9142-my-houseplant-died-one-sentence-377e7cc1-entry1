from pathlib import Path

# The plant heard water every night and still died thirsty: the cruelty
# is the joke, so the sentence stays one clean causal snap.
SENTENCE = (
    "Your sitter played me rain sounds every night for a week, "
    "so I died of thirst listening to weather I couldn't drink."
)


def main():
    assert 1 <= len(SENTENCE) <= 200
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
