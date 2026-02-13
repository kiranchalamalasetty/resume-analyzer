import pdfplumber
def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF resume file.
    :param pdf_path: The path to the resume PDF
    :return: The extracted text from the PDF as a string
    """
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text +=page_text + '\n'
    except Exception as e:
        print('Error reading PDF:',e)
    return text
