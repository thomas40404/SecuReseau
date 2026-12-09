#!/usr/bin/env python3
"""
Génère les faux documents "fuités" de NovaCorp, avec métadonnées piégées,
pour l'exercice OSINT. À lancer UNE FOIS pendant la préparation (avant de
builder l'image Docker) ; les fichiers générés sont ensuite copiés tels
quels dans le conteneur nginx.

Corrigé OSINT (ce que les étudiants doivent retrouver) :
  - Auteur probable      : J. Dupont
  - Logiciel utilisé     : Microsoft Word / Adobe Acrobat (selon fichier)
  - Ville / localisation : Louvain-la-Neuve (GPS planté dans la photo JPG)
  - Indice mot de passe  : motif "Prénom + Année de naissance" (ex. Julien1991)
    glissé dans les commentaires du PDF et dans l'organigramme HTML, à
    recouper avec le prénom "Julien" trouvé dans les propriétés DOCX.
"""
import os
from datetime import datetime

OUT = os.path.join(os.path.dirname(__file__), "docs")
os.makedirs(OUT, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. DOCX — note interne, propriétés "Auteur" piégées
# ---------------------------------------------------------------------------
from docx import Document
from docx.oxml.ns import qn

doc = Document()
doc.add_heading("NovaCorp — Note interne confidentielle", level=1)
doc.add_paragraph(
    "Objet : migration du portail client vers la nouvelle infrastructure.\n\n"
    "Suite à la réunion du comité technique, le portail client "
    "(client.novacorp.local) sera migré d'ici la fin du trimestre. "
    "Merci de ne PAS communiquer ce document en dehors du service IT."
)
doc.add_paragraph(
    "Pour toute question, contacter Julien Dupont (service infrastructure), "
    "poste interne 4102."
)
doc.add_paragraph(
    "Rappel sécurité : le compte de service temporaire utilisé pendant la "
    "migration suit la politique de mot de passe standard du service "
    "(prénom + année de naissance de l'utilisateur), à changer après la "
    "bascule."
)

core_props = doc.core_properties
core_props.author = "Julien Dupont"
core_props.last_modified_by = "Julien Dupont"
core_props.comments = "Brouillon interne - ne pas diffuser"
core_props.created = datetime(2026, 9, 14, 9, 31)
core_props.modified = datetime(2026, 9, 14, 10, 2)

docx_path = os.path.join(OUT, "note-interne-migration.docx")
doc.save(docx_path)
print(f"[+] {docx_path}")

# ---------------------------------------------------------------------------
# 2. PDF — brochure publique avec métadonnées + commentaire caché
# ---------------------------------------------------------------------------
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

pdf_path = os.path.join(OUT, "novacorp-brochure.pdf")
c = canvas.Canvas(pdf_path, pagesize=A4)
c.setTitle("NovaCorp - Brochure institutionnelle")
c.setAuthor("J. Dupont")
c.setSubject("Présentation NovaCorp 2026")
c.setCreator("Adobe Acrobat Pro - poste IT-042")
c.setKeywords("novacorp, confidentiel, brouillon, Julien1991, FLAG{osint_metadonnees_exposees}")  # indice + flag plantés

width, height = A4
c.setFont("Helvetica-Bold", 20)
c.drawString(2 * 72 / 2.54, height - 3 * 72 / 2.54, "NovaCorp")
c.setFont("Helvetica", 12)
c.drawString(2 * 72 / 2.54, height - 4 * 72 / 2.54,
             "Votre partenaire en solutions logistiques depuis 2009.")
c.drawString(2 * 72 / 2.54, height - 4.6 * 72 / 2.54,
             "Siège social : Louvain-la-Neuve, Belgique")
c.showPage()
c.save()
print(f"[+] {pdf_path}")

# ---------------------------------------------------------------------------
# 3. JPG — photo d'équipe avec GPS EXIF planté (Louvain-la-Neuve)
# ---------------------------------------------------------------------------
from PIL import Image
import piexif

img_path = os.path.join(OUT, "equipe-it-novacorp.jpg")
img = Image.new("RGB", (800, 600), color=(60, 90, 130))

def deg_to_dms_rational(deg):
    d = int(deg)
    m = int((deg - d) * 60)
    s = round((deg - d - m / 60) * 3600 * 100)
    return [(d, 1), (m, 1), (s, 100)]

# Louvain-la-Neuve approx : 50.6686 N, 4.6134 E
gps_ifd = {
    piexif.GPSIFD.GPSLatitudeRef: "N",
    piexif.GPSIFD.GPSLatitude: deg_to_dms_rational(50.6686),
    piexif.GPSIFD.GPSLongitudeRef: "E",
    piexif.GPSIFD.GPSLongitude: deg_to_dms_rational(4.6134),
}
zeroth_ifd = {
    piexif.ImageIFD.Software: "Adobe Photoshop 24.0 (poste IT-042)",
    piexif.ImageIFD.Artist: "Julien Dupont",
}
exif_dict = {"0th": zeroth_ifd, "GPS": gps_ifd}
exif_bytes = piexif.dump(exif_dict)
img.save(img_path, exif=exif_bytes, quality=90)
print(f"[+] {img_path}")

print("\nTous les documents ont été générés dans:", OUT)
