"""Guías para familias y docentes: artículos originales del sitio."""
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse

from ..config import templates
from ..database import SessionLocal
from ..guias import GUIAS, GUIAS_BY_SLUG
from ..models import Story

router = APIRouter(tags=["guias"])


def _related_stories(ids: list[int]) -> list[dict]:
    db = SessionLocal()
    try:
        out = []
        for sid in ids:
            s = db.get(Story, sid)
            if s:
                out.append({"id": s.id, "titulo": s.titulo, "portada": s.portada or "", "descripcion": s.descripcion or ""})
        return out
    except Exception:
        return []
    finally:
        db.close()


@router.get("/guias", response_class=HTMLResponse)
async def guias_index(request: Request):
    return templates.TemplateResponse(
        "guias.html", {"request": request, "adsense_enabled": True, "guias": GUIAS}
    )


@router.get("/guias/{slug}", response_class=HTMLResponse)
async def guia_page(request: Request, slug: str):
    guia = GUIAS_BY_SLUG.get(slug)
    if guia is None:
        return templates.TemplateResponse(
            "404.html", {"request": request, "adsense_enabled": False}, status_code=404
        )
    otras = [g for g in GUIAS if g["slug"] != slug][:3]
    return templates.TemplateResponse(
        "guia.html",
        {
            "request": request,
            "adsense_enabled": True,
            "guia": guia,
            "otras": otras,
            "cuentos": _related_stories(guia.get("cuentos") or []),
        },
    )
