"""Vytvoří samostatné HTML stránky pro GitHub Pages ve složce docs."""
from html import escape
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
SITE = ROOT / "docs"
PUBLIC_DOMAIN = "gdrwork.de"
PAGES = (
    ("", "Startseite", "home.html", "home.css", "GDR WORK s.r.o. ist ein tschechisches Bauunternehmen für Sanierung, Hochbau und technische Isolierung. Eigene Teams übernehmen Gewerke und Bauabschnitte."),
    ("services", "Leistungen", "fragments/services.html", "sections.css", "Bauleistungen von GDR WORK: Erdarbeiten, Rohbau, Ausbau und Rohrisolierung mit Blechummantelung für Leitungen und Industrieanlagen."),
    ("projects", "Projekte", "fragments/projects.html", "sections.css", "Ausgeführte Projekte von GDR WORK s.r.o. in Bildern: Rohrleitungen, Dämmarbeiten und Blechummantelungen in Industrieanlagen."),
    ("about-us", "Über uns", "fragments/about.html", "contact-about.css", "Lernen Sie das Bauunternehmen GDR WORK s.r.o. kennen: unsere Erfahrung im Hochbau, in der Sanierung und im Anlagenbau."),
    ("get-a-quote", "Kontakt", "fragments/contact.html", "contact-about.css", "Kontaktieren Sie GDR WORK s.r.o. für ein Bauangebot oder eine Zusammenarbeit. Hier finden Sie Telefon, E-Mail und die Anschrift in Prag."),
)
THANK_YOU = ("danke", "Vielen Dank", "fragments/thanks.html", "contact-about.css", "Kontakt zur deutschsprachigen Koordinatorin von GDR WORK nach Ihrer Anfrage.")


def build():
    SITE.mkdir(exist_ok=True)
    layout = (ROOT / "layout.html").read_text(encoding="utf-8-sig")
    for route, title, source, css, description in (*PAGES, THANK_YOU):
        base = "../" if route else "./"
        nav = []
        for path, label, *_ in PAGES:
            current = ' aria-current="page"' if path == route else ""
            nav.append(f'<a href="{base}{path + "/" if path else ""}"{current}>{label.upper()}</a>')
        content = (ROOT / source).read_text(encoding="utf-8-sig")
        if route == "get-a-quote":
            content += '\n<script defer src="{{base}}contact.js"></script>'
        page = layout.replace("{{main}}", content)
        values = {
            "nav": "\n".join(nav), "title": escape(title), "description": escape(description),
            "body_class": "inner-page" if route else "landing-page",
            "brand": '<strong>GDR</strong> work s. r.&nbsp;o.' if route else
                     '<img src="{{base}}assets/brand/gdr-work.png" width="286" height="134" alt="GDR WORK">',
            "css": css, "base": base, "public_url": f"https://{PUBLIC_DOMAIN}/",
        }
        for key, value in values.items():
            page = page.replace("{{" + key + "}}", value)
        if "{{" in page:
            raise ValueError(f"Nenahrazená proměnná v {source}")
        directory = SITE / route
        directory.mkdir(exist_ok=True)
        (directory / "index.html").write_text(page, encoding="utf-8")
    for name in ("site.js", "site.css", "home.css", "contact-about.css", "sections.css", "contact.js", "sections-gallery.js"):
        shutil.copyfile(ROOT / name, SITE / name)
    shutil.copytree(ROOT / "assets", SITE / "assets", dirs_exist_ok=True)
    (SITE / ".nojekyll").touch()
    (SITE / "CNAME").write_bytes(PUBLIC_DOMAIN.encode("ascii"))


if __name__ == "__main__":
    build()
