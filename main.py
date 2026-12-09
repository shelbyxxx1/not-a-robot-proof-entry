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


if __name__ == "__main__":
    main()
