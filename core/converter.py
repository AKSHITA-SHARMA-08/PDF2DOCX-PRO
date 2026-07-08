from pdf2docx import Converter


def convert_pdf_to_docx(pdf_path, docx_path):
    cv = Converter(pdf_path)

    try:
        cv.convert(docx_path)
    finally:
        cv.close()