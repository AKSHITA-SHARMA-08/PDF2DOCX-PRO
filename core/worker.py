from PySide6.QtCore import QObject, Signal

from core.converter import convert_pdf_to_docx


class Worker(QObject):

    finished = Signal()
    error = Signal(str)

    def __init__(self, pdf, docx):
        super().__init__()

        self.pdf = pdf
        self.docx = docx

    def run(self):

        try:

            convert_pdf_to_docx(self.pdf, self.docx)

            self.finished.emit()

        except Exception as e:

            self.error.emit(str(e))