from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.db.session import SessionLocal
from app.domains.pipeline.seed import seed_pipeline_stages


def seed() -> None:
    db = SessionLocal()
    try:
        seed_pipeline_stages(db)
    finally:
        db.close()


if __name__ == "__main__":
    seed()
    print("Pipeline stages seeded.")
