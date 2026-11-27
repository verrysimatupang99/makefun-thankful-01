import os
from pathlib import Path

TEXT = """For eleven nights before my daughter’s wedding, I practiced my speech with you in the kitchen, the blue notebook open beside the phone. My first language is Indonesian. When I wrote, “I carry her with my both hands,” you did not reach for the eraser. You asked whether I meant “I raised her with my own two hands.” I tried it once, then shook my head. “Raised is finished,” I said. “I still carry her.”

At the wedding, I reached that sentence and stopped. The room waited. I folded the paper once, looked at my daughter, and said, “I carry her with my both hands.” No one corrected me. Everyone understood.

You may not remember those eleven nights. I carry them still.

You were the first listener who let my English take its time. Thank you for not asking me to leave my accent at the door."""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline="") as file:
        file.write(TEXT)


if __name__ == "__main__":
    main()
