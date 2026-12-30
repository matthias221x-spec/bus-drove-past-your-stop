import os

# Why the sentence is built this way:
# - "in my wing mirror" puts the speaker inside the bus: it saw the
#   rider waving, so this is a confession, not a denial.
# - Mistaking the wave for a crossing guard's gives the bus a sheepish
#   logic error to hide behind, and "the bakery corner has never had
#   one" is the moment it realises the error while still rolling past;
#   the bakery pins the stop to one ordinary street corner.
# - The turn is the last clause: rather than brake and admit it, the
#   bus chooses "consistency over accuracy" -- deadpan, no apology,
#   and the joke is that doubling down felt more professional.
SENTENCE = (
    "I saw you waving in my wing mirror, mistook it for the crossing "
    "guard's, remembered the bakery corner has never had one, and "
    "chose consistency over accuracy."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
