# Two stars, one claimed ankle.
import pathlib

REVIEW = (
    "Two stars: he read my slow blink as love, not me deciding which "
    "ankle under the duvet was already mine."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(REVIEW, encoding="utf-8")
