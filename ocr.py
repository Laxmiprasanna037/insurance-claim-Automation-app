# Copy this ENTIRE content and replace everything in utils/ocr.py

import os

try:
    import fitz  # PyMuPDF
    PYMUPDF_AVAILABLE = True
except ImportError:
    PYMUPDF_AVAILABLE = False

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        if PYMUPDF_AVAILABLE:
            try:
                print("📄 PDF detected: extracting text with PyMuPDF...")
                doc = fitz.open(file_path)
                text = ""
                
                for page_num in range(len(doc)):
                    page = doc.load_page(page_num)
                    page_text = page.get_text()
                    text += page_text + "\n"
                
                doc.close()
                print("✅ PDF text extraction completed.")
                return text.strip()
                
            except Exception as e:
                print("❌ PDF processing failed:", e)
                return ""
        else:
            print("❌ PyMuPDF not available. Install with: pip install PyMuPDF")
            return ""
    else:
        print("❌ Image processing not available. Please use PDF files for now.")
        return "Image processing temporarily disabled. Please upload PDF files."