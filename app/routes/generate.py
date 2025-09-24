from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.responses import FileResponse
from .. import models, database
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

router = APIRouter()


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/{profile_id}")
def generate_cv(profile_id: int, db: Session = Depends(get_db)):
    profile = db.query(models.Profile).filter(models.Profile.id == profile_id).first()
    if not profile:
        raise HTTPException(status_code=404, detail="Perfil não encontrado")

    # Gera o PDF
    file_path = f"curriculo_{profile.id}.pdf"
    c = canvas.Canvas(file_path, pagesize=letter)

    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, profile.full_name)

    c.setFont("Helvetica", 12)
    c.drawString(100, 720, f"Contato: {profile.contact}")
    c.drawString(100, 700, f"Resumo: {profile.summary}")
    c.drawString(100, 680, f"Experiências: {profile.experiences}")
    c.drawString(100, 660, f"Formação: {profile.education}")
    c.drawString(100, 640, f"Habilidades: {profile.skills}")

    c.save()

    return FileResponse(
        path=file_path, filename=file_path, media_type="application/pdf"
    )
