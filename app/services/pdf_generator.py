
from pathlib import Path
from io import BytesIO

from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import white, black


BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATE_PATH = BASE_DIR / "templates" / "authorization_template.pdf"


def generate_authorization_pdf(data: dict) -> BytesIO:

    required_fields = [
        "colliery",
        "area",
        "sales_order_number",
        "date",
        "quantity",
        "coal_type",
        "transport_partner",
    ]

    # Validate required fields
    for field in required_fields:
        if not str(data.get(field, "")).strip():
            raise ValueError(f"Missing required field: {field}")

    if not TEMPLATE_PATH.exists():
        raise FileNotFoundError(
            f"PDF template not found: {TEMPLATE_PATH}"
        )

    reader = PdfReader(str(TEMPLATE_PATH))
    original_page = reader.pages[0]

    width = float(original_page.mediabox.width)
    height = float(original_page.mediabox.height)

    buffer = BytesIO()

    pdf = canvas.Canvas(buffer, pagesize=(width, height))

    # ------------------------------------------------
    # 1. Replace Colliery
    # ------------------------------------------------
    pdf.setFillColor(white)
    pdf.rect(65, 525, 350, 24, fill=1, stroke=0)

    pdf.setFillColor(black)
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(78, 539, data["colliery"])

    # ------------------------------------------------
    # 2. Replace Area
    # ------------------------------------------------
    pdf.setFillColor(white)
    pdf.rect(65, 498, 300, 24, fill=1, stroke=0)

    pdf.setFillColor(black)
    pdf.setFont("Helvetica-Bold", 9)
    pdf.drawString(78, 512, data["area"])

    # ------------------------------------------------
    # 3. Replace Complete Sales Order Line
    # ------------------------------------------------
    # Cover the original Sales Order text completely.
    pdf.setFillColor(white)
    pdf.rect(52, 400, 490, 30, fill=1, stroke=0)

    pdf.setFillColor(black)
    pdf.setFont("Helvetica-Bold", 8)

    order_details = (
        f"Ref :- Sales Order  {data['sales_order_number']}   "
        f"Dtd : {data['date']} for "
        f"{data['quantity']} MT {data['coal_type']}."
    )

    pdf.drawString(55, 413, order_details)

    # ------------------------------------------------
    # 4. Replace Transport Partner Paragraph
    # ------------------------------------------------
    pdf.setFillColor(white)
    pdf.rect(65, 335, 475, 42, fill=1, stroke=0)

    pdf.setFillColor(black)
    pdf.setFont("Helvetica-Bold", 9)

    line_one = (
        "With reference to the above we are authorizing "
        f"{data['transport_partner']} to lift"
    )

    line_two = (
        "and transport the coal to our plant on our behalf, "
        "His specimen signature is attested here for Your Record."
    )

    pdf.drawString(90, 365, line_one)
    pdf.drawString(78, 349, line_two)

    # Finish overlay PDF
    pdf.save()
    buffer.seek(0)

    # ------------------------------------------------
    # 5. Merge Overlay With Original PDF
    # ------------------------------------------------
    overlay_reader = PdfReader(buffer)

    writer = PdfWriter(clone_from=reader)
    writer.pages[0].merge_page(overlay_reader.pages[0])

    output = BytesIO()
    writer.write(output)
    output.seek(0)

    return output
