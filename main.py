"""Matchmaking, as narrated by the coldest witness in the kitchen."""

from pathlib import Path

PROFILE_FROM_THE_CRISPER = (
    "Seeks partner who won't judge three hot sauces, one heroic lemon, "
    "and leftovers I keep naming like pets I plan to finish."
)


def publish_profile() -> str:
    if not PROFILE_FROM_THE_CRISPER.strip() or len(PROFILE_FROM_THE_CRISPER) > 200:
        raise ValueError("profile must be non-empty and within 200 chars")
    shelf = Path("/output/entry.txt")
    shelf.parent.mkdir(parents=True, exist_ok=True)
    shelf.write_text(PROFILE_FROM_THE_CRISPER + "\n", encoding="utf-8")
    print(PROFILE_FROM_THE_CRISPER)
    return PROFILE_FROM_THE_CRISPER


if __name__ == "__main__":
    publish_profile()
