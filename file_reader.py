from pypdf import PdfReader

def read_pdf(file_path):
#   Reads a PDF file and returns its text content
    reader = PdfReader(file_path)
    pages = len(reader.pages)
    extracted_text = ""
    for i in range(pages):
        extracted_text += reader.pages[i].extract_text()
    return extracted_text