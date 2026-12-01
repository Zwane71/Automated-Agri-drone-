
from pydantic import BaseModel, ConfigDict, Field

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from core.database import get_db
from core.treatment_models import (
    Crop,
    Disease,
    Treatment,
    DiseaseTreatment,
    TreatmentSource,
)


router = APIRouter(
    prefix="/api/v1/treatments",
    tags=["Treatments"],
)
SAFETY_DISCLAIMER = (
    "AI-generated disease identification and treatment guidance may be "
    "incorrect. Results are provided for informational purposes and should "
    "not replace professional agricultural advice. Confirm the disease "
    "before applying any treatment. Always follow product label instructions "
    "and local agricultural regulations."
)


class CropRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    slug: str
    description: str | None


class TreatmentSourceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    organization: str | None
    url: str | None
    country: str | None
    verification_status: str


class TreatmentRead(BaseModel):
    id: int
    name: str
    category: str
    description: str
    instructions: str
    safety_notes: str | None
    application_instructions: str | None
    active_ingredient: str | None
    requires_label_confirmation: bool
    is_verified: bool
    sources: list[TreatmentSourceRead] = Field(default_factory=list)


class DiseaseRead(BaseModel):
    id: int
    name: str
    slug: str
    simple_explanation: str
    symptoms: str | None
    prevention: str | None
    when_to_seek_help: str | None
    disclaimer: str = SAFETY_DISCLAIMER
    treatments: list[TreatmentRead] = Field(default_factory=list)

class CropDiseaseRead(CropRead):
    disclaimer: str = SAFETY_DISCLAIMER
    diseases: list[DiseaseRead] = Field(default_factory=list)

@router.get("/crops", response_model=list[CropRead])
def list_treatment_crops(
    db: Session = Depends(get_db),
):
    return db.scalars(
        select(Crop).order_by(Crop.name)
    ).all()


@router.get("/crops/{crop_slug}", response_model=CropDiseaseRead)
def get_crop_diseases(
    crop_slug: str,
    db: Session = Depends(get_db),
):
    crop = db.scalar(
        select(Crop)
        .options(
            selectinload(Crop.diseases)
            .selectinload(Disease.disease_treatments)
            .selectinload(DiseaseTreatment.treatment)
            .selectinload(Treatment.sources)
        )
        .where(Crop.slug == crop_slug)
    )

    if crop is None:
        raise HTTPException(
            status_code=404,
            detail="Crop not found.",
        )

    published_diseases = [
        disease
        for disease in crop.diseases
        if disease.is_published
    ]

    result_diseases = []

    for disease in published_diseases:
        treatments = []

        for link in disease.disease_treatments:
            treatment = link.treatment

            if treatment is None:
                continue

            treatments.append(
                TreatmentRead(
                    id=treatment.id,
                    name=treatment.name,
                    category=treatment.category,
                    description=treatment.description,
                    instructions=treatment.instructions,
                    safety_notes=treatment.safety_notes,
                    application_instructions=(
                        treatment.application_instructions
                    ),
                    active_ingredient=treatment.active_ingredient,
                    requires_label_confirmation=(
                        treatment.requires_label_confirmation
                    ),
                    is_verified=treatment.is_verified,
                    sources=[
                        source
                        for source in treatment.sources
                        if source.verification_status == "VERIFIED"
                    ],
                )
            )

        result_diseases.append(
            DiseaseRead(
                id=disease.id,
                name=disease.name,
                slug=disease.slug,
                simple_explanation=disease.simple_explanation,
                symptoms=disease.symptoms,
                prevention=disease.prevention,
                when_to_seek_help=disease.when_to_seek_help,
                treatments=treatments,
            )
        )

    return CropDiseaseRead(
        id=crop.id,
        name=crop.name,
        slug=crop.slug,
        description=crop.description,
        diseases=result_diseases,
    )


@router.get("/diseases/{disease_slug}", response_model=DiseaseRead)
def get_disease_details(
    disease_slug: str,
    db: Session = Depends(get_db),
):
    disease = db.scalar(
        select(Disease)
        .options(
            selectinload(Disease.disease_treatments)
            .selectinload(DiseaseTreatment.treatment)
            .selectinload(Treatment.sources)
        )
        .where(
            Disease.slug == disease_slug,
            Disease.is_published.is_(True),
        )
    )

    if disease is None:
        raise HTTPException(
            status_code=404,
            detail="Disease not found.",
        )

    treatments = []

    for link in disease.disease_treatments:
        treatment = link.treatment

        if treatment is None:
            continue

        treatments.append(
            TreatmentRead(
                id=treatment.id,
                name=treatment.name,
                category=treatment.category,
                description=treatment.description,
                instructions=treatment.instructions,
                safety_notes=treatment.safety_notes,
                application_instructions=(
                    treatment.application_instructions
                ),
                active_ingredient=treatment.active_ingredient,
                requires_label_confirmation=(
                    treatment.requires_label_confirmation
                ),
                is_verified=treatment.is_verified,
                sources=[
                    source
                    for source in treatment.sources
                    if source.verification_status == "VERIFIED"
                ],
            )
        )

    return DiseaseRead(
        id=disease.id,
        name=disease.name,
        slug=disease.slug,
        simple_explanation=disease.simple_explanation,
        symptoms=disease.symptoms,
        prevention=disease.prevention,
        when_to_seek_help=disease.when_to_seek_help,
        treatments=treatments,
    )
