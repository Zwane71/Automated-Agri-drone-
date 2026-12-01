
from sqlalchemy import select

from core.database import SessionLocal
from core.treatment_models import (
    Crop,
    Disease,
    Treatment,
    DiseaseTreatment,
    TreatmentSource,
)


TREATMENT_DATA = {
    "cabbage": {
        "black-rot": {
            "name": "Cabbage black rot - non-chemical management",
            "description": (
                "Reduce the spread of black rot by using clean planting material, "
                "removing infected crop remains and controlling cabbage-family weeds."
            ),
            "instructions": (
                "1. Use clean, disease-free seeds and healthy seedlings.\n"
                "2. Remove infected plants and crop remains from the field.\n"
                "3. Rotate cabbage with crops outside the cabbage family.\n"
                "4. Control wild mustard and other cabbage-family weeds.\n"
                "5. Avoid overhead irrigation where possible.\n"
                "6. Clean tools and equipment before using them in healthy fields."
            ),
            "safety_notes": (
                "Do not move infected plants through healthy crop areas. "
                "Dispose of infected material safely."
            ),
            "verified": True,
            "source": {
                "title": "Black Rot - Cole Crops Pest Management Guidelines",
                "organization": "University of California Agriculture and Natural Resources",
                "url": "https://ipm.ucanr.edu/agriculture/cole-crops/black-rot/",
            },
        },
        "alternaria-leaf-spot": {
            "name": "Cabbage Alternaria leaf spot - non-chemical management",
            "description": (
                "Reduce Alternaria leaf spot by using healthy planting material, "
                "removing infected plant remains and reducing prolonged leaf wetness."
            ),
            "instructions": (
                "1. Use healthy seeds and disease-free seedlings.\n"
                "2. Remove infected leaves and old crop remains.\n"
                "3. Rotate cabbage with crops outside the cabbage family.\n"
                "4. Give plants enough space for air circulation.\n"
                "5. Water at the soil level where possible.\n"
                "6. Inspect older leaves regularly for new spots."
            ),
            "safety_notes": (
                "Avoid handling plants while they are wet where possible. "
                "Confirm the disease if symptoms resemble other leaf spots."
            ),
            "verified": True,
            "source": {
                "title": "Cabbage leaf spot diagnosis and crop disease management",
                "organization": "University of Minnesota Extension",
                "url": "https://apps.extension.umn.edu/garden/diagnose/plant/vegetable/cabbage/leavesspots.html",
            },
        },
        "downy-mildew": {
            "name": "Cabbage downy mildew - non-chemical management",
            "description": (
                "General cultural practices to reduce prolonged moisture "
                "around cabbage leaves and limit the spread of affected plant material."
            ),
            "instructions": (
                "1. Avoid overcrowding plants and seedlings.\n"
                "2. Provide enough space for air to move between plants.\n"
                "3. Water early in the day and avoid unnecessary leaf wetness.\n"
                "4. Remove severely affected leaves and plants.\n"
                "5. Clear infected crop remains after harvest.\n"
                "6. Rotate cabbage with crops outside the cabbage family."
            ),
            "safety_notes": (
                "These are general moisture and crop-hygiene practices. "
                "Seek agricultural advice if the disease spreads rapidly."
            ),
            "verified": False,
            "source": {
                "title": "Cabbage leaf spot and downy mildew diagnosis",
                "organization": "University of Minnesota Extension",
                "url": "https://apps.extension.umn.edu/garden/diagnose/plant/vegetable/cabbage/leavesspots.html",
            },
        },
        "bacterial-leaf-spot": {
            "name": "Cabbage bacterial leaf spot - non-chemical management",
            "description": (
                "General hygiene and planting-material practices intended "
                "to reduce the spread of bacterial leaf diseases."
            ),
            "instructions": (
                "1. Use healthy seeds and seedlings from a reputable supplier.\n"
                "2. Avoid working among wet plants.\n"
                "3. Water at the soil level instead of over the leaves.\n"
                "4. Remove infected plant remains.\n"
                "5. Clean tools and equipment regularly.\n"
                "6. Rotate with crops outside the cabbage family.\n"
                "7. Seek confirmation because different leaf diseases can look similar."
            ),
            "safety_notes": (
                "The exact cause of cabbage leaf spots should be confirmed "
                "before choosing a disease-specific treatment."
            ),
            "verified": False,
            "source": {
                "title": "Preplant disease management - Cole Crops",
                "organization": "University of California Agriculture and Natural Resources",
                "url": "https://ipm.ucanr.edu/agriculture/cole-crops/preplant/",
            },
        },
    },

    "maize": {
        "northern-corn-leaf-blight": {
            "name": "Maize northern corn leaf blight - non-chemical management",
            "description": (
                "Reduce northern corn leaf blight through resistant varieties, "
                "crop rotation and management of infected maize remains."
            ),
            "instructions": (
                "1. Choose maize varieties with resistance or tolerance where available.\n"
                "2. Rotate maize with non-grass crops.\n"
                "3. Manage infected maize remains after harvest.\n"
                "4. Control grass weeds that may host the disease.\n"
                "5. Inspect lower leaves regularly for long cigar-shaped lesions.\n"
                "6. Maintain balanced crop nutrition."
            ),
            "safety_notes": (
                "Choose varieties suitable for your local growing conditions. "
                "Ask an agricultural officer for help selecting them."
            ),
            "verified": True,
            "source": {
                "title": "KCEP Maize Extension and Training Manual",
                "organization": "Kenya Agricultural and Livestock Research Organization",
                "url": "https://www.kcepcral.go.ke/wp-content/uploads/2017/04/KCEP-Maize-Extension-and-Training-Manual.pdf",
            },
        },
        "common-rust": {
            "name": "Maize common rust - non-chemical management",
            "description": (
                "Use resistant maize varieties and monitor crops regularly "
                "to reduce the impact of common rust."
            ),
            "instructions": (
                "1. Choose maize varieties with good resistance to common rust.\n"
                "2. Inspect leaves regularly, especially during cool and wet weather.\n"
                "3. Record fields where rust has occurred.\n"
                "4. Ask local agricultural officers about suitable resistant varieties.\n"
                "5. Maintain healthy crop growth and balanced nutrition."
            ),
            "safety_notes": (
                "Variety resistance can differ. Check which varieties are suitable "
                "for your area."
            ),
            "verified": True,
            "source": {
                "title": "Sweet Corn Diseases and Control Measures",
                "organization": "Cornell University",
                "url": "https://www.vegetables.cornell.edu/pest-management/disease-factsheets/sweet-corn-diseases-and-control-measures/",
            },
        },
        "gray-leaf-spot": {
            "name": "Maize gray leaf spot - non-chemical management",
            "description": (
                "Reduce gray leaf spot by using resistant varieties, rotating crops "
                "and managing infected maize residues."
            ),
            "instructions": (
                "1. Plant resistant or tolerant maize varieties where available.\n"
                "2. Rotate maize with non-host crops.\n"
                "3. Manage infected maize residues after harvest.\n"
                "4. Maintain good field hygiene.\n"
                "5. Inspect lower leaves regularly for rectangular lesions.\n"
                "6. Maintain balanced soil fertility."
            ),
            "safety_notes": (
                "Crop rotation and residue management should be adapted "
                "to local soil and farming conditions."
            ),
            "verified": True,
            "source": {
                "title": "Sweet Corn Diseases and Control Measures",
                "organization": "Cornell University",
                "url": "https://www.vegetables.cornell.edu/pest-management/disease-factsheets/sweet-corn-diseases-and-control-measures/",
            },
        },
        "southern-corn-leaf-blight": {
            "name": "Maize southern corn leaf blight - non-chemical management",
            "description": (
                "Reduce southern corn leaf blight by planting resistant varieties "
                "and reducing infected crop residues."
            ),
            "instructions": (
                "1. Use resistant or tolerant maize varieties where available.\n"
                "2. Rotate maize with other crops.\n"
                "3. Remove or properly manage infected maize remains after harvest.\n"
                "4. Control volunteer maize plants.\n"
                "5. Inspect leaves regularly during warm, wet weather."
            ),
            "safety_notes": (
                "Use locally suitable varieties and follow local guidance "
                "for managing crop residues."
            ),
            "verified": True,
            "source": {
                "title": "KCEP Maize Extension and Training Manual",
                "organization": "Kenya Agricultural and Livestock Research Organization",
                "url": "https://www.kcepcral.go.ke/wp-content/uploads/2017/04/KCEP-Maize-Extension-and-Training-Manual.pdf",
            },
        },
    },

    "tomato": {
        "early-blight": {
            "name": "Tomato early blight - non-chemical management",
            "description": (
                "Reduce early blight by improving airflow, limiting soil splash "
                "and removing infected leaves and crop remains."
            ),
            "instructions": (
                "1. Space plants properly to improve airflow.\n"
                "2. Use mulch to reduce soil splashing onto leaves.\n"
                "3. Water at the base of plants rather than over the leaves.\n"
                "4. Remove infected lower leaves carefully.\n"
                "5. Remove infected crop remains after harvest.\n"
                "6. Rotate tomatoes with crops outside the same plant family."
            ),
            "safety_notes": (
                "Do not remove too many healthy leaves. Confirm the disease "
                "if symptoms are unclear."
            ),
            "verified": True,
            "source": {
                "title": "Early Blight of Tomatoes",
                "organization": "University of Maryland Extension",
                "url": "https://extension.umd.edu/resource/early-blight-tomatoes",
            },
        },
        "late-blight": {
            "name": "Tomato late blight - non-chemical management",
            "description": (
                "Late blight can spread rapidly. Early reporting, removal "
                "of infected material and field hygiene are important."
            ),
            "instructions": (
                "1. Inspect tomato and potato crops frequently during cool, wet weather.\n"
                "2. Remove suspected infected plants promptly after seeking advice.\n"
                "3. Do not leave infected potatoes or tomatoes in piles near fields.\n"
                "4. Use healthy planting material.\n"
                "5. Remove volunteer potato and tomato plants where practical.\n"
                "6. Clean tools and equipment used in affected areas."
            ),
            "safety_notes": (
                "Late blight is serious and can spread quickly. Contact an "
                "agricultural officer immediately if it is suspected."
            ),
            "verified": True,
            "source": {
                "title": "Managing Tomato Diseases Successfully",
                "organization": "Cornell University",
                "url": "https://www.vegetables.cornell.edu/pest-management/disease-factsheets/managing-tomato-diseases-successfully/",
            },
        },
        "septoria-leaf-spot": {
            "name": "Tomato Septoria leaf spot - non-chemical management",
            "description": (
                "Reduce Septoria leaf spot by keeping foliage dry, improving airflow "
                "and removing infected leaves."
            ),
            "instructions": (
                "1. Space plants to improve air circulation.\n"
                "2. Use mulch to reduce soil splashing.\n"
                "3. Water at the base of plants.\n"
                "4. Remove infected lower leaves carefully.\n"
                "5. Remove infected plant material after harvest.\n"
                "6. Monitor lower leaves regularly."
            ),
            "safety_notes": (
                "Avoid handling wet plants where possible. Do not remove "
                "so many leaves that healthy plants become weakened."
            ),
            "verified": True,
            "source": {
                "title": "Septoria Leaf Spot of Tomatoes",
                "organization": "University of Maryland Extension",
                "url": "https://extension.umd.edu/resource/septoria-leaf-spot-tomatoes",
            },
        },
        "bacterial-spot": {
            "name": "Tomato bacterial spot - non-chemical management",
            "description": (
                "Reduce bacterial spot by using healthy planting material, "
                "keeping foliage dry and improving field hygiene."
            ),
            "instructions": (
                "1. Use healthy seeds and inspect seedlings before planting.\n"
                "2. Avoid overhead watering where possible.\n"
                "3. Water at the base of plants, preferably in the morning.\n"
                "4. Space plants to improve airflow.\n"
                "5. Avoid working among wet plants.\n"
                "6. Clean tools between affected and healthy plants.\n"
                "7. Remove or bury infected crop remains after harvest.\n"
                "8. Rotate away from tomatoes and peppers."
            ),
            "safety_notes": (
                "Bacterial spot can be difficult to distinguish from other diseases. "
                "Seek confirmation if symptoms are uncertain."
            ),
            "verified": True,
            "source": {
                "title": "Bacterial Spot of Tomato and Pepper",
                "organization": "University of Minnesota Extension",
                "url": "https://extension.umn.edu/agriculture/specialty-crops/vegetable-farming/disease-management/bacterial-spot-of-tomato-and-pepper",
            },
        },
    },

    "potato": {
        "early-blight": {
            "name": "Potato early blight - non-chemical management",
            "description": (
                "Reduce early blight by maintaining healthy crop growth, "
                "rotating crops and managing infected plant remains."
            ),
            "instructions": (
                "1. Use healthy seed potatoes.\n"
                "2. Rotate potatoes with non-host crops.\n"
                "3. Remove infected crop remains after harvest.\n"
                "4. Control volunteer potato plants and related weeds.\n"
                "5. Avoid unnecessary water stress and maintain balanced nutrition.\n"
                "6. Inspect older leaves regularly for target-shaped spots."
            ),
            "safety_notes": (
                "Use seed potatoes from reliable sources. Keep records of "
                "fields where early blight has occurred."
            ),
            "verified": True,
            "source": {
                "title": "Early Blight - Potato Pest Management Guidelines",
                "organization": "University of California Agriculture and Natural Resources",
                "url": "https://ipm.ucanr.edu/agriculture/potato/early-blight/",
            },
        },
        "late-blight": {
            "name": "Potato late blight - non-chemical management",
            "description": (
                "Late blight requires urgent attention. Monitor crops, remove "
                "sources of infection and avoid leaving infected tubers near fields."
            ),
            "instructions": (
                "1. Use healthy certified seed potatoes.\n"
                "2. Inspect crops regularly, especially during cool, wet weather.\n"
                "3. Remove infected plants and manage infected tubers safely.\n"
                "4. Destroy or properly manage potato cull piles.\n"
                "5. Control volunteer potato plants.\n"
                "6. Avoid excessive or unnecessary overhead irrigation.\n"
                "7. Seek agricultural advice immediately if late blight is suspected."
            ),
            "safety_notes": (
                "Late blight can destroy crops quickly. Do not leave infected "
                "potatoes or plant remains where they can spread the disease."
            ),
            "verified": True,
            "source": {
                "title": "Late Blight in Potato",
                "organization": "North Dakota State University and University of Minnesota",
                "url": "https://www.ndsu.edu/sites/default/files/fileadmin/potatopathology/2023/pp1849_Late_Blight_in_Potato.pdf",
            },
        },
        "verticillium-wilt-early-dying": {
            "name": "Potato Verticillium wilt - non-chemical management",
            "description": (
                "Reduce the risk of Verticillium wilt through healthy planting material, "
                "suitable crop rotation and resistant varieties where available."
            ),
            "instructions": (
                "1. Use healthy seed potatoes.\n"
                "2. Choose varieties with suitable resistance where available.\n"
                "3. Rotate potatoes with crops that are not affected by the disease.\n"
                "4. Keep records of fields where Verticillium wilt has occurred.\n"
                "5. Control volunteer potatoes and weeds.\n"
                "6. Seek advice if plants show early yellowing and wilting."
            ),
            "safety_notes": (
                "The fungus can survive in soil for a long time. Crop rotation "
                "does not guarantee that affected soil becomes disease-free."
            ),
            "verified": True,
            "source": {
                "title": "Verticillium Wilt - Potato Diagnosis",
                "organization": "University of Minnesota Extension",
                "url": "https://apps.extension.umn.edu/garden/diagnose/plant/vegetable/potato/leavesspots.html",
            },
        },
        "alternaria-leaf-spot": {
            "name": "Potato Alternaria leaf spot - non-chemical management",
            "description": (
                "Reduce Alternaria leaf diseases by using healthy seed potatoes, "
                "managing crop residues and avoiding prolonged leaf wetness."
            ),
            "instructions": (
                "1. Use healthy certified seed potatoes.\n"
                "2. Rotate potatoes with non-host crops.\n"
                "3. Remove infected crop remains after harvest.\n"
                "4. Maintain healthy plant growth and balanced nutrition.\n"
                "5. Avoid keeping leaves wet overnight where possible.\n"
                "6. Inspect older leaves regularly.\n"
                "7. Seek confirmation if symptoms resemble early blight."
            ),
            "safety_notes": (
                "Alternaria leaf spot and early blight can look similar. "
                "The exact cause may need confirmation."
            ),
            "verified": True,
            "source": {
                "title": "Alternaria Diseases Fact Sheet",
                "organization": "Potatoes South Africa",
                "url": "https://www.potatoes.co.za/wp-content/uploads/2022/09/1.-Alternaria-Diseases-Fact-Sheet-2016.pdf",
            },
        },
    },
}


def seed_treatments():
    db = SessionLocal()

    crops_added = 0
    treatments_added = 0
    treatments_updated = 0
    links_added = 0
    sources_added = 0

    try:
        for crop_slug, diseases_data in TREATMENT_DATA.items():
            crop = db.scalar(
                select(Crop).where(Crop.slug == crop_slug)
            )

            if crop is None:
                raise ValueError(
                    f"Crop '{crop_slug}' was not found. "
                    "Run the crop and disease seed script first."
                )

            for disease_slug, data in diseases_data.items():
                disease = db.scalar(
                    select(Disease).where(
                        Disease.crop_id == crop.id,
                        Disease.slug == disease_slug,
                    )
                )

                if disease is None:
                    raise ValueError(
                        f"Disease '{crop_slug}/{disease_slug}' was not found."
                    )

                treatment_name = data["name"]

                treatment = db.scalar(
                    select(Treatment).where(
                        Treatment.name == treatment_name
                    )
                )

                if treatment is None:
                    treatment = Treatment(
                        name=treatment_name,
                        category="CULTURAL",
                        description=data["description"],
                        instructions=data["instructions"],
                        safety_notes=data["safety_notes"],
                        application_instructions=None,
                        active_ingredient=None,
                        requires_label_confirmation=False,
                        is_verified=data["verified"],
                    )
                    db.add(treatment)
                    db.flush()
                    treatments_added += 1

                else:
                    treatment.category = "CULTURAL"
                    treatment.description = data["description"]
                    treatment.instructions = data["instructions"]
                    treatment.safety_notes = data["safety_notes"]
                    treatment.application_instructions = None
                    treatment.active_ingredient = None
                    treatment.requires_label_confirmation = False
                    treatment.is_verified = data["verified"]
                    treatments_updated += 1

                link = db.scalar(
                    select(DiseaseTreatment).where(
                        DiseaseTreatment.disease_id == disease.id,
                        DiseaseTreatment.treatment_id == treatment.id,
                    )
                )

                if link is None:
                    db.add(
                        DiseaseTreatment(
                            disease_id=disease.id,
                            treatment_id=treatment.id,
                            is_primary=True,
                        )
                    )
                    links_added += 1

                source_data = data["source"]

                source = db.scalar(
                    select(TreatmentSource).where(
                        TreatmentSource.treatment_id == treatment.id,
                        TreatmentSource.title == source_data["title"],
                        TreatmentSource.url == source_data["url"],
                    )
                )

                if source is None:
                    db.add(
                        TreatmentSource(
                            treatment_id=treatment.id,
                            title=source_data["title"],
                            organization=source_data["organization"],
                            url=source_data["url"],
                            country=None,
                            verification_status=(
                                "VERIFIED" if data["verified"] else "PENDING"
                            ),
                        )
                    )
                    sources_added += 1

                else:
                    source.organization = source_data["organization"]
                    source.verification_status = (
                        "VERIFIED" if data["verified"] else "PENDING"
                    )

        db.commit()

        print("Treatment library seed completed.")
        print(f"New treatments added: {treatments_added}")
        print(f"Existing treatments updated: {treatments_updated}")
        print(f"Disease-treatment links added: {links_added}")
        print(f"Treatment sources added: {sources_added}")
        print("Existing disease publication statuses were not changed.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_treatments()
