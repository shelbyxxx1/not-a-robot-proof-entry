import os


SENTENCE = (
    "I tore up my shopping list before binning it because "
    "six packets of biscuits looked premeditated."
)


def main() -> None:
    output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_directory, exist_ok=True)
    output_path = os.path.join(output_directory, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output_file:
        output_file.write(SENTENCE + "\n")

    with open(output_path, "rb") as output_file:
        written_entry = output_file.read()
    if written_entry != (SENTENCE + "\n").encode("utf-8"):
        raise SystemExit(
            "Entry verification failed: expected the sentence and exactly one trailing newline."
        )

    written_sentence = written_entry[:-1].decode("utf-8")
    if not 1 <= len(written_sentence) <= 250:
        raise SystemExit("Entry verification failed: sentence must contain 1-250 characters.")
    if len(written_sentence.split()) > 25:
        raise SystemExit("Entry verification failed: sentence exceeds the 25-word limit.")


if __name__ == "__main__":
    main()
