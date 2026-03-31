# 🏢 UrbanProof – Applied AI Builder (DDR Report Generation)

This project is an **AI-powered document intelligence system** built for the **UrbanProof Applied AI Builder assignment**.

The system reads two technical property inspection documents:

- **Sample Report.pdf** → site inspection observations
- **Thermal Images.pdf** → thermal findings and temperature readings

and automatically generates a **Detailed Diagnostic Report (DDR)** in a client-friendly format.

---

## 📌 Objective

The goal of this assignment is to design a reliable AI workflow that:

- Extracts relevant observations from both documents
- Combines findings logically
- Avoids duplicate points
- Handles missing or conflicting details
- Generates a clear **client-ready DDR report**
- Includes relevant extracted images

---

## ⚙️ Workflow / System Design

```text
Input PDFs
   ↓
Text + Image Extraction
   ↓
Structured Data Parsing
   ↓
Logical Merging
   ↓
Conflict / Missing Data Handling
   ↓
DDR Report Generation
   ↓
DOCX Output
```

---

## 🚀 Features

### ✅ Document Parsing
- Extracts text from PDFs using **PyMuPDF**
- Extracts relevant images from inspection and thermal reports

### ✅ Intelligent Structuring
- Combines inspection and thermal findings area-wise
- Extracts key fields like:
  - Hotspot
  - Coldspot
  - Device details
  - Serial number

### ✅ Reliability Handling
- Avoids duplication
- Handles missing data using:
  ```text
  Not Available
  ```
- Supports conflict identification between reports

### ✅ Final DDR Output
The generated DDR includes:

1. Property Issue Summary
2. Area-wise Observations
3. Probable Root Cause
4. Severity Assessment
5. Recommended Actions
6. Additional Notes
7. Missing / Unclear Information

---

## 🛠️ Tech Stack

- **Python**
- **PyMuPDF (fitz)**
- **python-docx**
- **Regex (re)**

---

## 📂 Project Structure

```text
UrbanProof_assignment/
│
├── main.py
├── README.md
├── requirements.txt
│
├── input/
│   ├── Sample Report.pdf
│   └── Thermal Images.pdf
│
├── images/
│
└── output/
    └── DDR_Report.docx
```

---

## ▶️ How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python main.py
```

---

## 📄 Output

The generated report will be saved in:

```text
output/DDR_Report.docx
```

---

## 📈 Future Improvements

- LLM-based observation extraction
- Better semantic area mapping
- Automatic image embedding inside the DOCX
- Advanced severity reasoning
- API / web deployment

---

## 🎯 Assignment Focus

This solution is designed to be:

- **generalizable**
- **modular**
- **reliable**
- **client-friendly**

and can work on similar inspection and thermal reports.

---

## 👨‍💻 Author

**Musharrif Shaikh**
