import argparse
import os

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--title", required=True)
    parser.add_argument("--infile", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    with open(args.infile, "r", encoding="utf-8") as infile:
        txt = infile.read().strip()

    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="H1",
            parent=styles["Title"],
            fontSize=20,
            leading=24,
            spaceAfter=12,
        )
    )
    code_style = ParagraphStyle(
        name="Code",
        fontName="Courier",
        fontSize=9,
        leading=11,
        backColor=colors.HexColor("#F5F6F8"),
        borderColor=colors.HexColor("#DADDE2"),
        borderWidth=0.6,
        borderPadding=6,
        spaceBefore=6,
        spaceAfter=10,
    )

    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    doc = SimpleDocTemplate(
        args.out,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.9 * inch,
        bottomMargin=0.75 * inch,
    )
    story = [Paragraph(args.title, styles["H1"]), Spacer(1, 10), Preformatted(txt, code_style)]
    doc.build(story)


if __name__ == "__main__":
    main()
