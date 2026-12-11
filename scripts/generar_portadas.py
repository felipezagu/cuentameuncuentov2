# -*- coding: utf-8 -*-
"""
Genera las portadas de los cuentos a partir de su PRIMERA ILUSTRACIÓN propia + el título.

Así ninguna portada depende de imágenes de libros o películas comerciales.
Salida: imagenes/portadas/<slug>.webp (900x1200) y imagenes/portadas/sm/<slug>.webp (300x400),
y actualiza el campo "portada" en cuentos.json.

    python scripts/generar_portadas.py --fuente /ruta/Grandstander-800.ttf
    python scripts/cargar_cuentos_en_db.py     # para llevar las rutas a la base de datos

La fuente debe ser un .ttf (Pillow no lee .woff2). Para usar otra escena como portada de un
cuento, agrega "portada_escena": <número de escena> a ese cuento en cuentos.json.
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "imagenes" / "portadas"
W, H, ART = 900, 1200, 900
PAPEL, TINTA = (255, 246, 227), (27, 22, 64)


def slug(s: str) -> str:
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]+", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def color_dominante(im: Image.Image) -> tuple:
    """Color más frecuente entre los saturados de la ilustración (para la franja y el lomo)."""
    small = im.convert("RGB").resize((48, 48)).quantize(8).convert("RGB")
    best, score = (91, 75, 224), -1
    for n, (r, g, b) in small.getcolors(48 * 48):
        mx, mn = max(r, g, b), min(r, g, b)
        sat = (mx - mn) / (mx or 1)
        s = n * (0.3 + sat) * (1 if 60 < mx < 235 else 0.3)
        if s > score:
            best, score = (r, g, b), s
    return tuple(int(c * 0.85) for c in best)


def partir(draw, texto, font, ancho):
    """Parte el título en líneas; si son dos, busca el corte que las deje más parejas."""
    palabras = texto.split()
    lineas, actual = [], ""
    for palabra in palabras:
        prueba = (actual + " " + palabra).strip()
        if draw.textlength(prueba, font=font) <= ancho or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    lineas.append(actual)
    if len(lineas) == 2:
        opciones = [(" ".join(palabras[:i]), " ".join(palabras[i:])) for i in range(1, len(palabras))]
        opciones = [o for o in opciones if all(draw.textlength(l, font=font) <= ancho for l in o)]
        if opciones:
            lineas = list(min(opciones, key=lambda o: abs(draw.textlength(o[0], font=font) - draw.textlength(o[1], font=font))))
    return lineas


def portada(ilustracion: Path, titulo: str, fuente: str) -> Image.Image:
    art = Image.open(ilustracion).convert("RGB")
    lado = min(art.size)
    art = art.crop(((art.width - lado) // 2, (art.height - lado) // 2, (art.width + lado) // 2, (art.height + lado) // 2))
    art = art.resize((ART, ART), Image.LANCZOS)
    tono = color_dominante(art)

    im = Image.new("RGB", (W, H), PAPEL)
    im.paste(art, (0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, ART, W, ART + 16], fill=tono)

    # Título: el tamaño más grande que quepa en 2 líneas (3 si es muy largo)
    caja_w, caja_h = W - 110, H - ART - 16 - 50
    for size in range(104, 40, -4):
        font = ImageFont.truetype(fuente, size)
        lineas = partir(d, titulo, font, caja_w)
        alto = len(lineas) * size * 1.08
        if len(lineas) <= 3 and alto <= caja_h and all(d.textlength(l, font=font) <= caja_w for l in lineas):
            break
    y = ART + 16 + (H - ART - 16 - alto) / 2 - size * 0.08
    for l in lineas:
        d.text(((W - d.textlength(l, font=font)) / 2, y), l, font=font, fill=TINTA)
        y += size * 1.08
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fuente", required=True, help="Ruta a un .ttf para el título")
    args = ap.parse_args()

    path = ROOT / "cuentos.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    (OUT / "sm").mkdir(parents=True, exist_ok=True)
    hechas = 0
    for c in data["cuentos"]:
        escenas = [e for e in c.get("escenas") or [] if e.get("imagen")]
        n = int(c.get("portada_escena") or 1)
        elegida = next((e for e in escenas if int(e.get("orden") or 0) == n), escenas[0] if escenas else None)
        if not elegida:
            print("SIN ILUSTRACIÓN:", c["titulo"])
            continue
        src = ROOT / elegida["imagen"].lstrip("/")
        if not src.is_file():
            print("NO EXISTE:", src)
            continue
        nombre = slug(c["titulo"]) + ".webp"
        im = portada(src, c["titulo"], args.fuente)
        im.save(OUT / nombre, "WEBP", quality=84, method=6)
        im.resize((300, 400), Image.LANCZOS).save(OUT / "sm" / nombre, "WEBP", quality=80, method=6)
        c["portada"] = f"/imagenes/portadas/{nombre}"
        hechas += 1
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{hechas} portadas generadas en {OUT}")


if __name__ == "__main__":
    main()
