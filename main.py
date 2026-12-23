from pathlib import Path

# 3 PM text message from an empty desk mug begging for a refill
LINE = "3 PM check-in: I've been empty since nine, I've memorized the ceiling, and I'm one dry hour away from introducing myself as a pencil holder."

def write_entry() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
