from src.docuguard.document_processor.pdf_extractor import extract_text

pdf_path = "data/raw/sample_certificate.pdf"

result = extract_text(pdf_path)

print(result)