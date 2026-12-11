from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
BRONZE_SIADE = DATA_DIR / "bronze" / "siade"
SILVER_SIADE = DATA_DIR / "silver" / "siade"
GOLD_DIR = DATA_DIR / "gold"

for path in [BRONZE_SIADE, SILVER_SIADE, GOLD_DIR]:
    path.mkdir(parents=True, exist_ok=True)

    