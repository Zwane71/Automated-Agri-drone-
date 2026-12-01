
from sqlalchemy import select

from core.database import SessionLocal
from core.treatment_models import Crop, Disease


CROP_DATA = {
    "cabbage": {
        "name": "Cabbage",
        "description": "Guidance for identifying and managing common cabbage diseases.",
        "diseases": [
            ("black-rot", "Black rot"),
            ("alternaria-leaf-spot", "Alternaria leaf spot"),
            ("downy-mildew", "Downy mildew"),
            ("bacterial-leaf-spot", "Bacterial leaf spot"),
        ],
    },
    "maize": {
        "name": "Maize",
        "description": "Guidance for identifying and managing common maize diseases.",
        "diseases": [
            ("northern-corn-leaf-blight", "Northern corn leaf blight"),
            ("common-rust", "Common rust"),
            ("gray-leaf-spot", "Gray leaf spot"),
            ("southern-corn-leaf-blight", "Southern corn leaf blight"),
        ],
    },
    "tomato": {
        "name": "Tomato",
        "description": "Guidance for identifying and managing common tomato diseases.",
        "diseases": [
            ("early-blight", "Early blight"),
            ("late-blight", "Late blight"),
            ("septoria-leaf-spot", "Septoria leaf spot"),
            ("bacterial-spot", "Bacterial spot"),
        ],
    },
    "potato": {
        "name": "Potato",
        "description": "Guidance for identifying and managing common potato diseases.",
        "diseases": [
            ("early-blight", "Early blight"),
            ("late-blight", "Late blight"),
            (
                "verticillium-wilt-early-dying",
                "Verticillium wilt (early dying)",
            ),
            ("alternaria-leaf-spot", "Alternaria leaf spot"),
        ],
    },
}


def seed_treatments():
    db = SessionLocal()

    try:
        crops_added = 0
        diseases_added = 0

        for crop_slug, crop_data in CROP_DATA.items():
            crop = db.scalar(
                select(Crop).where(Crop.slug == crop_slug)
            )

            if crop is None:
                crop = Crop(
                    name=crop_data["name"],
                    slug=crop_slug,
                    description=crop_data["description"],
                )
                db.add(crop)
                db.flush()
                crops_added += 1

            for disease_slug, disease_name in crop_data["diseases"]:
                disease = db.scalar(
                    select(Disease).where(
                        Disease.crop_id == crop.id,
                        Disease.slug == disease_slug,
                    )
                )

                if disease is None:
                    disease = Disease(
                        crop_id=crop.id,
                        name=disease_name,
                        slug=disease_slug,
                        simple_explanation=(
                            "Disease information is being reviewed. "
                            "Detailed farmer guidance will be added "
                            "after verification."
                        ),
                        is_published=False,
                    )
                    db.add(disease)
                    diseases_added += 1

        db.commit()

        print("Treatment library seed completed.")
        print(f"New crops added: {crops_added}")
        print(f"New diseases added: {diseases_added}")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_treatments()
