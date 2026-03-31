import fitz

def extract_pdf_content("C:\Users\MUSHARRIF\Downloads\Sample Report.pdf"):
    doc = fitz.open("C:\Users\MUSHARRIF\Downloads\Sample Report.pdf")

    text = ""
    images = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        text += page.get_text()

        for img_index, img in enumerate(page.get_images(full=True)):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]

            image_name = f"page_{page_num+1}_img_{img_index}.png"

            with open(image_name, "wb") as f:
                f.write(image_bytes)

            images.append(image_name)

    return text, images