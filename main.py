"""Final entry: houseplant performance review.

Revision: sharpened into appraisal language with a specific grievance
(yellowing, quarterly windowsill visits) on exactly one line.
"""
import os

TEXT = (
    "Review: Exceeds expectations at apologising, needs improvement at "
    "watering; I have yellowed twice awaiting your quarterly visit to the windowsill."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
