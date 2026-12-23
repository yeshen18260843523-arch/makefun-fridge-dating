"""A dating profile dictated by the appliance that knows too much."""

from pathlib import Path

CRISPER_CONFESSION = (
    "My owner seeks a partner who can accept wilted spinach, "
    "three open milk cartons, and March birthday cake he still "
    "calls 'perfectly good' at 2 a.m."
)

EVIDENCE_ON_THE_SHELVES = (
    "wilted spinach",
    "three open milk cartons",
    "March birthday cake",
    "perfectly good",
)

PROFILE_LIMIT = 200


def inspect_the_crisper(profile: str) -> str:
    """Check that the fridge has told the whole embarrassing truth."""
    if not 110 <= len(profile) <= PROFILE_LIMIT:
        raise ValueError(f"profile length {len(profile)} is out of range")
    if "\n" in profile or not profile.endswith("."):
        raise ValueError("the fridge gets exactly one tidy sentence")
    missing = [item for item in EVIDENCE_ON_THE_SHELVES if item not in profile]
    if missing:
        raise ValueError(f"missing shelf evidence: {missing}")
    if not profile.startswith("My owner seeks a partner"):
        raise ValueError("the fridge must introduce its owner")
    if "at 2 a.m." not in profile:
        raise ValueError("the midnight cake inspection must be disclosed")
    return profile


def deliver_the_profile(profile: str) -> Path:
    """Write to /output when possible, otherwise beside this script."""
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(profile, encoding="utf-8")
    except OSError:
        destination = Path(__file__).resolve().parent / "entry.txt"
        destination.write_text(profile, encoding="utf-8")
    return destination


if __name__ == "__main__":
    print(deliver_the_profile(inspect_the_crisper(CRISPER_CONFESSION)))
