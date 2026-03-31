import fitz
import os
from docx import Document
import re

os.makedirs("images", exist_ok=True)
os.makedirs("output", exist_ok=True)


def extract_text_and_images(pdf_path):
    doc = fitz.open("input/Thermal Images.pdf")
    pages_data = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text()

        images = []
        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)

            image_bytes = base_image["image"]
            ext = base_image["ext"]

            img_name = f"{os.path.basename(pdf_path)}_page_{page_num+1}_{img_index}.{ext}"
            img_path = os.path.join("images", img_name)

            with open(img_path, "wb") as f:
                f.write(image_bytes)

            images.append(img_path)

        if not images:
            images = ["Image Not Available"]

        pages_data.append({
            "page": page_num + 1,
            "text": text.strip(),
            "images": images
        })

    return pages_data


def merge_reports(inspection_data, thermal_data):
    merged = []

    max_len = max(len(inspection_data), len(thermal_data))

    for i in range(max_len):
        inspection = inspection_data[i] if i < len(inspection_data) else None
        thermal = thermal_data[i] if i < len(thermal_data) else None

        merged.append({
            "area": f"Area {i+1}",
            "inspection_observation": inspection["text"] if inspection else "Not Available",
            "thermal_observation": thermal["text"] if thermal else "Not Available",
            "images": (
                inspection["images"] if inspection else []
            ) + (
                thermal["images"] if thermal else []
            )
        })

    return merged
def parse_thermal_values(text):
    hotspot = re.search(r"Hotspot\s*:\s*([\d.]+\s*°C)", text)
    coldspot = re.search(r"Coldspot\s*:\s*([\d.]+\s*°C)", text)
    device = re.search(r"Device\s*:\s*(.*)", text)
    serial = re.search(r"Serial Number\s*:\s*(.*)", text)

    return {
        "hotspot": hotspot.group(1) if hotspot else "Not Available",
        "coldspot": coldspot.group(1) if coldspot else "Not Available",
        "device": device.group(1).strip() if device else "Not Available",
        "serial": serial.group(1).strip() if serial else "Not Available"
    }

from docx import Document

def generate_ddr_report(merged_data):
    doc = Document()
    doc.add_heading("Detailed Diagnostic Report (DDR)", 0)

    # 1. Property Issue Summary
    doc.add_heading("1. Property Issue Summary", level=1)
    doc.add_paragraph(
        "Thermal inspection indicates temperature variation in the inspected areas."
    )

    # 2. Area-wise Observations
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

        images = item["images"][:2] if item["images"] else ["Image Not Available"]

        for img in images:
            doc.add_paragraph(img)

    # 3. Probable Root Cause
    doc.add_heading("3. Probable Root Cause", level=1)
    doc.add_paragraph(
        "Possible thermal variation due to insulation differences or localized heat sources."
    )

    # 4. Severity Assessment
    doc.add_heading("4. Severity Assessment", level=1)
    doc.add_paragraph(
        "Low to Medium severity based on moderate temperature variation."
    )

    # 5. Recommended Actions
    doc.add_heading("5. Recommended Actions", level=1)
    doc.add_paragraph(
        "- Conduct physical inspection of the affected area\n"
        "- Verify insulation and nearby heat sources"
    )

    # 6. Additional Notes
    doc.add_heading("6. Additional Notes", level=1)
    doc.add_paragraph(
        "Further thermal scanning may improve diagnostic accuracy."
    )

    # 7. Missing or Unclear Information
    doc.add_heading("7. Missing or Unclear Information", level=1)
    doc.add_paragraph("Exact structural area name: Not Available")

    output_path = "output/DDR_Report.docx"
    doc.save(output_path)

    print(f"DDR report generated successfully: {output_path}")


def main():
    inspection_file = "input/Sample Report.pdf"
    thermal_file = "input/Thermal Images.pdf"
    inspection_data = extract_text_and_images(inspection_file)
    thermal_data = extract_text_and_images(thermal_file)

    merged_data = merge_reports(inspection_data, thermal_data)

    generate_ddr_report(merged_data)


if __name__ == "__main__":
    main()