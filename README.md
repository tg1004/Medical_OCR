# Medical OCR

A Python-based OCR (Optical Character Recognition) system that extracts structured information from medical documents such as prescriptions, patient records, and scanned PDFs. The project automates data extraction, reducing manual data entry effort and improving processing accuracy.

## 🚀 Features

* Upload medical PDFs and scanned documents
* Convert PDF pages into images using `pdf2image`
* Enhance image quality with OpenCV preprocessing
* Extract text using Tesseract OCR
* Parse and structure important medical information using Regex
* REST API built with FastAPI
* Modular and scalable backend architecture
* Automated testing support using Pytest

---

## 🛠️ Tech Stack

| Technology  | Purpose                   |
| ----------- | ------------------------- |
| Python      | Core Programming Language |
| FastAPI     | Backend API Framework     |
| OpenCV      | Image Preprocessing       |
| pdf2image   | PDF to Image Conversion   |
| pytesseract | OCR Text Extraction       |
| Regex       | Structured Data Parsing   |
| Pytest      | Testing Framework         |

---

## 📌 Problem Statement

Healthcare organizations often rely on manual data entry to extract information from prescriptions and patient documents. This process is time-consuming, error-prone, and difficult to scale.

This project automates the extraction of key information from medical documents using OCR and text-processing techniques, enabling faster and more accurate digitization of records.

---

## ⚙️ System Workflow

1. User uploads a medical PDF or scanned document.
2. PDF pages are converted into images using `pdf2image`.
3. OpenCV preprocessing improves image readability through:

   * Grayscale conversion
   * Noise reduction
   * Adaptive thresholding
4. Tesseract OCR extracts textual content from the processed image.
5. Regex-based parsers identify and extract structured fields.
6. Extracted information is returned through FastAPI endpoints in JSON format.

---

## 🏗️ Project Architecture

```text
Medical Document
        │
        ▼
 PDF/Image Upload
        │
        ▼
  PDF to Images
   (pdf2image)
        │
        ▼
 Image Processing
    (OpenCV)
        │
        ▼
   OCR Engine
 (pytesseract)
        │
        ▼
 Text Extraction
        │
        ▼
 Regex Parsing
        │
        ▼
 Structured JSON
        │
        ▼
 FastAPI Response
```

## 📂 Project Structure

```text
Medical_OCR/
│
├── src/
│   ├── api/
│   ├── ocr/
│   ├── parser/
│   ├── utils/
│   └── main.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/tg1004/Medical_OCR.git
cd Medical_OCR
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Download and install Tesseract:

* Windows: https://github.com/UB-Mannheim/tesseract/wiki
* Linux:

```bash
sudo apt install tesseract-ocr
```

Verify installation:

```bash
tesseract --version
```

---

## ▶️ Running the Application

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

Server will be available at:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 🧪 Running Tests

Execute test cases using Pytest:

```bash
pytest
```

---

## 📄 Example Output

```json
{
  "patient_name": "John Doe",
  "age": 45,
  "doctor_name": "Dr. Smith",
  "date": "2025-01-15",
  "prescription": [
    "Paracetamol 500mg",
    "Vitamin D3"
  ]
}
```

---

## 🎯 Key Benefits

* Reduces manual data entry effort
* Improves accuracy of medical record digitization
* Speeds up document processing workflows
* Provides structured data for downstream healthcare applications
* Easy integration with existing systems through REST APIs

---

## 🔮 Future Enhancements

* Handwritten prescription recognition
* Support for multiple document formats
* AI-based entity extraction using NLP models
* Multi-language OCR support
* Cloud deployment and storage integration

---

## 👨‍💻 Author

**Tanushree Gupta**

If you found this project useful, consider giving it a ⭐ on GitHub.
