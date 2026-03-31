from docx import Document

def generate_ddr_report(merged_data):
    doc = Document()
    doc.add_heading("Detailed Diagnostic Report (DDR)", 0)

    doc.add_heading("1. Property Issue Summary", level=1)
    doc.add_paragraph(
        "Thermal inspection indicates temperature variation in the inspected area."
    )

    doc.add_heading("2. Area-wise Observations", level=1)

    for item in merged_data:
        values = parse_thermal_values(item["thermal_observation"])

        doc.add_heading(item["area"], level=2)

        doc.add_paragraph(
            f"Hotspot: {values['hotspot']}\n"
            f"Coldspot: {values['coldspot']}\n"
            f"Device: {values['device']}\n"
            f"Serial Number: {values['serial']}"
        )

        doc.add_paragraph("Relevant Images:")

        # only show first 2 images
        imgs = item["images"][:2] if item["images"] else ["Image Not Available"]

        for img in imgs:
            doc.add_paragraph(img)

    doc.add_heading("3. Probable Root Cause", level=1)
    doc.add_paragraph(
        "Possible thermal variation due to insulation difference or localized heat source."
    )

    doc.add_heading("4. Severity Assessment", level=1)
    doc.add_paragraph(
        "Low to Medium – temperature variation observed but within moderate range."
    )

    doc.add_heading("5. Recommended Actions", level=1)
    doc.add_paragraph(
        "- Conduct physical inspection of affected area\n"
        "- Verify insulation and nearby heat sources"
    )

    doc.add_heading("6. Additional Notes", level=1)
    doc.add_paragraph("Further detailed thermal scans may improve accuracy.")

    doc.add_heading("7. Missing or Unclear Information", level=1)
    doc.add_paragraph("Exact structural context: Not Available")

    doc.save("output/DDR_Report.docx")